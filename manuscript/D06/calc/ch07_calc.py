"""D06 ch07: seed bank design, reserves and redundancy arithmetic.
Inputs marked ASSUMPTION are illustrations, not measurements. Run: python3 ch07_calc.py > ch07_calc.out.txt"""
import math, itertools

print("== 1. Sowing mass and reserve sizing (C10 ch3 worked example: 6.3 ha wheat, 125 kg/ha, 6,011.8 kg crop)")
area, rate, crop = 6.3, 125.0, 6011.8
sow = area*rate
print(f"one sowing = {area} x {rate} = {sow:.1f} kg; with C10 safety factor 1.3 = {sow*1.3:.0f} kg ({sow*1.3/crop:.1%} of crop)")
for germ in (0.95, 0.85, 0.70):
    print(f"  at {germ:.0%} germination, sowing mass to hold the same live-seed rate = {sow/germ:.0f} kg")
print("  reserve of j sowings as share of one harvest (sowing 787.5 kg, crop 6011.8 kg):")
for j in (1,2,3):
    print(f"    j={j}: {j*sow/crop:.1%} of one harvest per year held")
m=8
print("  at m-fold yield, 1/m of a harvest per sowing: ", {mm: f"{1/mm:.1%}" for mm in (5,6,8,10)})

print("== 2. Run of failed seasons: P(at least one run of j failures in Y years), independent seasons at chance q")
def p_run(q, j, Y):
    # state = current run length (0..j-1); absorbing at j
    s=[1.0]+[0.0]*(j-1); absorbed=0.0
    for _ in range(Y):
        n=[0.0]*j
        for r,pr in enumerate(s):
            n[0]+=pr*(1-q)
            if r+1==j: absorbed+=pr*q
            else: n[r+1]+=pr*q
        s=n
    return absorbed
for Y in (20,50):
    print(f" Y={Y} years")
    for q in (0.03,0.10,0.20,0.21):
        print("  q=%.2f: "%q + "  ".join(f"j={j}: {p_run(q,j,Y):.2%}" for j in (1,2,3,4)))
print(" Overrun of a reserve of j sowings needs a run of j+1 failures (Y=20):")
for q in (0.03,0.10,0.21):
    print(f"  q={q}: "+"  ".join(f"j={j}: {p_run(q,j+1,20):.2%}" for j in (1,2,3)))
# Monte Carlo check (seeded LCG, no library randomness)
def mc(q,j,Y,N=200000):
    x=12345; hit=0
    for _ in range(N):
        run=0; ok=False
        for _ in range(Y):
            x=(1103515245*x+12345)%2**31
            if x/2**31<q:
                run+=1
                if run>=j: ok=True;break
            else: run=0
        hit+=ok
    return hit/N
print(" MC check q=0.10,j=2,Y=20:", f"{mc(0.10,2,20):.3f}", "vs exact", f"{p_run(0.10,2,20):.3f}")

print("== 3. Reserve must survive the wait (wheat, ch01 constant sets A/B, years from 99 to 85 percent)")
sets={"A":(9.04,5.18,0.0351,0.000475),"B":(9.42,5.86,0.0329,0.000478)}
def yrs(s,m,t,p_end=85.0):
    KE,CW,CH,CQ=sets[s]; sg=10**(KE-CW*math.log10(m)-CH*t-CQ*t*t)
    Ki=2.0*0+ 2.326  # probit(99%)
    # probit units: ki=probit(99)=2.326; p=probit(85)=1.036
    pe={85.0:1.036,50.0:0.0}[p_end]
    return (Ki-pe)*sg/365.25
for name,m,t in [("warm house 12%, 20C",12,20),("cool cellar 12%, 5C",12,5),("sealed jar 10%, 5C",10,5),("unheated shed 14%, 0C",14,0),("freezer 12%, -18C",12,-18)]:
    a,b=yrs("A",m,t),yrs("B",m,t)
    print(f"  {name}: {b:.1f} (B) to {a:.1f} (A) years to 85%; reserve j=1 needs 2 y, j=2 needs 3 y, j=3 needs 4 y: " + ", ".join(f"j={j} {'yes' if b>=j+1 else 'NO'}/{'yes' if a>=j+1 else 'NO'}" for j in (1,2,3)) + " (set B/set A)")
print("  regeneration interval rule: regrow before predicted germination reaches 85% under set B; with 20% safety margin:")
for name,m,t in [("cool cellar 12%, 5C",12,5),("sealed jar 10%, 5C",10,5),("freezer 12%, -18C",12,-18)]:
    b=yrs("B",m,t); print(f"   {name}: interval = {0.8*b:.1f} years")

print("== 4. Regeneration workload: accessions per year = N / interval")
for N in (60,150,300):
    for T in (3,5,8,12):
        print(f"  {N} accessions, interval {T} y -> {N/T:.1f} regrowths per year")
print("  seeds an accession must hold (ch02 test schedule + sowing for regrowth):")
tests=[("year0",100),("y1",200),("y2",200),("y3",200),("y5",200),("y8",200)]
tot_test=sum(n for _,n in tests)
print("   test seeds across 8 years:",tot_test)
for plants,g,tm in ((30,0.85,1.0),(60,0.85,1.0)):
    sown=math.ceil(plants/g)
    print(f"   regrowth {plants} plants at {g:.0%} germination: sow {sown} seeds; accession total {tot_test+sown+500} incl. 500 reserve (ch02 rule 400 test + 500)")

print("== 5. Losing every copy: P(all k sites lost in Y years), annual loss chance p per site, independent")
for p in (0.005,0.02,0.05):
    row=[]
    for k in (1,2,3):
        one=1-(1-p)**20
        row.append(f"k={k}: {one**k:.4%}")
    print(f"  p={p:.3f} (20 y): "+"  ".join(row))
print("  with a common cause (same fire, same keeper error) of chance c per year hitting all sites, p=0.02, k=2:")
for c in (0.0,0.002,0.01):
    p=0.02
    lose_year=c+(1-c)*(p**2)
    print(f"   c={c}: annual loss of all {lose_year:.4%}, 20 y {1-(1-lose_year)**20:.2%}")

print("== 6. Key holders: n holders, k needed. u = chance a holder is unavailable on the day, d = chance a holder acts against rule")
for n,k in [(1,1),(2,2),(3,2),(3,3),(5,3),(5,2)]:
    u,d=0.10,0.02
    avail=sum(math.comb(n,i)*(1-u)**i*u**(n-i) for i in range(k,n+1))
    comp=sum(math.comb(n,i)*d**i*(1-d)**(n-i) for i in range(k,n+1))
    print(f"  n={n}, k={k}: access when needed {avail:.3%}; k defect together {comp:.5%}")

print("== 7. Seed is not food: what the reserve would feed (C10 figures: 3,400 kcal/kg, 10% loss, 2,000 kcal/person/day)")
kcal=3400*0.9
for people in (50,100,300):
    for j,label in ((1,"one sowing"),(2,"two sowings")):
        mass=sow*j
        days=mass*kcal/(2000*people)
        print(f"  {people} people, {label} ({mass:.0f} kg wheat): {days:.1f} days of food")
print("  versus the next harvest the same seed produces at 6-fold:", round(sow*6), "kg (", round(sow*6*kcal/(2000*100)), "days for 100 people )")

print("== 8. Store room sizing (ASSUMPTION bulk density wheat 770 kg/m3, peas 780, pail 20 L, jar 1 L)")
dens={"wheat":770,"pea":780,"barley":620}
for crop_,kg in (("wheat",sow*2*2),("pea",300*1.5*2*2),):
    vol=kg/dens[crop_]
    pails=math.ceil(vol/0.020/0.85)  # 85% fill
    print(f"  {crop_}: {kg:.0f} kg (2 sowings x 2 sites) = {vol:.2f} m3 -> {pails} 20-L pails at 85% fill")
pails=math.ceil((sow*4)/770/0.020/0.85)
foot=0.33*0.33
print(f"  floor area for {pails} pails, 2 high on 2 shelf tiers (4 per footprint cell of 0.33 x 0.33 m): {pails/4*foot:.1f} m2 of shelf footprint; x2 for aisles = {pails/4*foot*2:.1f} m2")
print("  small-lot jars: 300 accessions x 3 jars (working, reserve, other site) x 0.5 L each =", 300*3*0.5, "L ->", 300*3, "jars; 1 jar per 10x10 cm, 4 tiers =", 300*3*0.01/4, "m2 footprint")

print("== 9. Drying and desiccant for a bank-scale lot: water to remove, 100 kg wheat 14% -> 10%")
m=100; f=m*(1-0.14)/(1-0.10); print(f"  final {f:.1f} kg, remove {m-f:.2f} kg water")
print("== 10. Register: audits. 300 accessions, 5 minutes each per inspection = ", 300*5/60, "hours")
