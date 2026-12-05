"""D06 ch06: grafting, cuttings, clonal crop arithmetic. Inputs marked ASSUMPTION are illustrations."""
import math
def binom_ge(n,p,k): return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def need(n_want,p,conf=0.95):
    n=n_want
    while binom_ge(n,p,n_want)<conf: n+=1
    return n
print("== 1. Grafts to make to get N living trees at take rate p (95% confidence of at least N)")
for N in (10,20,50):
    for p in (0.8,0.6,0.4):
        print(f"want {N} trees, take {p:.0%}: make {need(N,p)} grafts (expected {N/p:.1f})")
print("== 2. Scionwood: a graft needs a piece with 3 to 4 buds; one 40 cm shoot with a bud every 3 cm gives pieces")
shoot_cm=40; bud_gap=3; buds=shoot_cm//bud_gap; pieces=buds//4  # discard tip 3 buds
print("buds on shoot", buds, "; usable pieces of 4 buds after discarding tip 4 buds:", (buds-4)//4)
print("Shoots needed for 30 grafts at 2 usable pieces/shoot:", math.ceil(30/2))
print("== 3. Budding (chip or T): one bud per rootstock; bud sticks of 25 cm with 8 usable buds; buds for 40 stocks at 70% take: ", need(40,0.7), "buds ->", math.ceil(need(40,0.7)/8), "sticks")
print("== 4. Rootstock seedlings: apple seed 2 per fruit? crab apple 8 seeds/fruit assumed; stratification chill 60 to 90 days at 1 to 5 C [UNVERIFIED]")
print("Seeds sown for 100 usable stock plants at 70% germination x 60% survive to pencil thickness:", math.ceil(100/(0.7*0.6)))
print("Crabapple fruits needed at 8 seeds/fruit and 60% filled seeds:", math.ceil(math.ceil(100/(0.7*0.6))/(8*0.6)))
print("Nursery bed: 100 stocks in rows 75 cm apart, 20 cm in row: m of row", 100*0.20, "; area m2", 100*0.20*0.75)
print("== 5. Orchard spacing and tree numbers (ASSUMPTION spacings)")
for name,sp in [("hardy apple standard-ish 5 m x 5 m",25),("compact 3 m x 4 m",12),("plum 4 m x 4 m",16),("bush fruit 1.5 m x 3 m",4.5)]:
    print(f"{name}: {sp} m2/plant -> {10000/sp:.0f} plants per hectare; 20 plants need {20*sp} m2")
print("== 6. Cuttings: strike rate and numbers")
for N in (10,30,100):
    for p in (0.8,0.5,0.3): print(f"want {N} rooted cuttings at strike {p:.0%}: stick {need(N,p)}")
print("Currant/gooseberry hardwood cutting 20 cm; one 1.5 m cane yields", int(150//20), "cuttings; canes for 60 cuttings:", math.ceil(60/7))
print("Willow/poplar/saskatoon cutting length 20 cm, buried 2/3: below ground cm", round(20*2/3,1))
print("== 7. Layering: stool bed mounded; a bed of 5 mother plants yielding 6 rooted layers each per year:", 5*6)
print("Raspberry sucker bed: 10 canes spread 2 per m of row; new canes per m ~ 10 assumed; m of row for 100 plants:", 100/10)
print("== 8. Seed potato arithmetic (spacing 30 cm in rows 75 cm apart from library)")
sp=0.30*0.75; per_m2=1/sp
print(f"plants per m2 {per_m2:.2f}; per 100 m2 {100*per_m2:.0f}")
for piece_g in (40,60,80):
    print(f"cut piece {piece_g} g: seed per 100 m2 = {100*per_m2*piece_g/1000:.1f} kg")
print("Whole seed tuber 60 g mean, 100 m2:", round(100*per_m2*60/1000,1), "kg")
yield_kg_m2=2.0   # library 1.5-3 per m2 midpoint
print("Yield 2 kg/m2 on 100 m2:", 100*yield_kg_m2, "kg ; multiplication ratio kg harvested per kg seed (60 g pieces):", round(100*yield_kg_m2/(100*per_m2*0.06),1))
print("Fraction of the harvest to set aside as next seed (pieces 60 g, 10% extra for rot):", round(1.1*100*per_m2*0.06/(100*yield_kg_m2)*100,1),"percent")
print("Seed tuber size band 40 to 80 g; per kg of seed number of tubers at 60 g:", round(1000/60,1))
print("Cut pieces from 120 g tuber at 2 eyes minimum: pieces", 2, "of ~60 g")
print("== 9. Virus build-up and roguing: infected plants fraction f; rogue efficiency e; spread factor s per year")
f=0.02
for e in (0.0,0.5,0.9):
    for s in (3,): 
        x=f
        out=[]
        for yr in range(1,6):
            x=min(1,x*(1-e)*s); out.append(round(x*100,1))
        print(f"start {f:.0%}, rogue efficiency {e:.0%}, annual multiplication {s}x of remaining infected share: yearly % infected {out}  (ILLUSTRATION)")
print("Chance a random sample of 60 plants contains no virus-affected plant if true rate is 5%:", round(0.95**60,3), "; if 2%:", round(0.98**60,3))
print("Plants to inspect to be 95% sure to see at least one at rate 2%:", math.ceil(math.log(.05)/math.log(.98)))
print("== 10. Garlic: cloves per bulb, planting area and multiplication")
cloves=8  # ASSUMPTION
print("cloves per bulb", cloves, "; plant 10 cm in row, rows 25 cm: per m2", round(1/(0.10*0.25)))
for plant_m2 in (10,50):
    n=plant_m2*40
    bulbs=n/cloves
    print(f"{plant_m2} m2 = {n} cloves = {bulbs:.0f} bulbs planting stock needed; harvest at {n*0.9:.0f} bulbs (90% survive)  -> keep {math.ceil(n/cloves)} bulbs (largest) of {n*0.9:.0f} for replant: {100*math.ceil(n/cloves)/(n*0.9):.0f}% of crop")
print("Bulbil/topset garlic and Egyptian onion: bulbils per stalk ~ 30 assumed; stalks for 300 bulbils:", 10)
print("Multiplication of garlic by cloves per year: x", cloves, " minus eaten: need 1 in", cloves, "bulbs to replant (12.5% of the crop by number, more by weight since the largest are kept)")
print("== 11. Living collection risk: tree lost per year probability q; copies c at separate sites")
for q in (0.02,0.05,0.10):
    for c in (1,2,3):
        loss10=1-(1-q)**10; allgone=loss10**c
        print(f"annual loss {q:.0%}, copies {c}: P(one copy dead within 10 y) {loss10:.2f}; P(all copies dead in 10 y, independent) {allgone:.4f}")
print("With replacement of any lost copy each year by grafting from a survivor, P(all copies dead the same year) for c=3, q=5%:", f"{0.05**3:.6f}", "per year")
print("== 12. Seedling apple: chance that a seedling is worth keeping (ASSUMPTION 2%): seedlings to raise for 95% chance of >=1 keeper:", math.ceil(math.log(.05)/math.log(.98)), "; for 3 keepers:", need(3,0.02))
print("Years to first fruit from seed (assumption 5 to 8 years): orchard of 150 seedlings area at 3 m x 3 m m2:", 150*9)
print("== 13. Scion storage: mass loss. Scion wood 20 g; wrapped in damp paper in bag at 0 to 2 C; check weekly; discard if shoot mass loss exceeds 15% (illustration)", 20*0.15,"g")
print("Cutting window central Alberta: scionwood cut Feb to early Mar while dormant and frozen; graft late Apr to May as buds swell (UNVERIFIED).")
print("== 14. Wax and knife: tape or wax quantity: 1 graft needs 3 g wax or 15 cm of tape (assumption); 100 grafts need", 100*3,"g wax =", 0.3,"kg;", 100*15/100, "m tape")
print("Beeswax 1 part: tallow 1 part: resin 4 parts by mass for 500 g batch gives masses:", 500*4/6, 500/6, 500/6, "(recipe class illustration [UNVERIFIED])")
