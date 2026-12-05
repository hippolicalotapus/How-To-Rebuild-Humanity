"""D06 ch05: crossing arithmetic. Every number quoted in ch05 prints here.
Inputs marked ASSUMPTION are illustrations, not measured."""
import math
print("== 1. Crosses needed for a target number of F1 seeds")
def crosses(target_seeds, seeds_per_head, success):
    return math.ceil(target_seeds/(seeds_per_head*success))
# ASSUMPTION: pea pod 5 seeds per pollinated flower, success 0.5; wheat floret 1 grain/floret, 20 florets crossed per head, success 0.3
print("Pea: 100 F1 seeds wanted, 5 seeds/pod, 50% of crosses set:", crosses(100,5,0.5), "flowers to cross")
print("Pea: same at 30% success:", crosses(100,5,0.3))
print("Wheat: 100 F1 seeds, 15 florets crossed per head (assume 1 grain/floret), 30% set:", math.ceil(100/(15*0.3)), "heads")
print("Squash: 6 F1 plants need ~ 1 fruit, seeds/fruit 200 assumed, success 0.6 -> fruits for 100 F1 seeds:", math.ceil(100/200/0.6) , "(round up to 3 for safety)")
print("Tomato: 40 seeds/fruit assumed, success 0.5, want 100 F1 seeds:", math.ceil(100/40/0.5), "pollinations")
print("== 2. Probability at least k crosses succeed (binomial), n crosses at p")
def binom_ge(n,p,k):
    return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
for n,p,k in [(10,0.5,3),(20,0.5,3),(20,0.3,3),(30,0.3,3),(40,0.3,5)]:
    print(f"n={n}, p={p}, P(>= {k} successes) = {binom_ge(n,p,k):.3f}")
print("== 3. Selfing contamination: if emasculation misses a fraction m of anthers and species selfs, off-type share among 'F1'")
for m in (0.01,0.05,0.10,0.20):
    print(f"escape rate {m:.0%}: expected selfed (false) plants in 50 F1 seedlings = {50*m:.1f}")
print("Chance 50 seedlings from a 5% escape rate contain zero selfs:", round((0.95)**50,3))
print("Seedlings to check so a 5% selfing rate shows >=1 off-type with P=0.95:", math.ceil(math.log(.05)/math.log(.95)))
print("== 4. F2 genotypes of a cross of two pure lines differing at n independent genes")
for n in (1,2,3,4,5,6,8,10):
    same_as_F1=0.5**n
    all_dom=0.75**n
    pure_either_parent_type=0.25**n*2  # homozygous like parent A or like parent B
    print(f"n={n:2d}: F2 plants heterozygous at every gene (like F1) {100*same_as_F1:7.3f}% ; showing all-dominant look {100*all_dom:6.2f}% ; homozygous exactly like either parent {100*pure_either_parent_type:9.5f}% ; genotype classes {3**n}")
print("== 5. Heterozygosity kept in saved F1 seed (F2) and later (single locus), selfing: 50,25,12.5...")
for g in range(1,7): print(f"F{g+1}: {100*0.5**g:.2f}% heterozygous per locus")
print("== 6. Plants needed in F2 to see one plant homozygous recessive at n loci (P=0.95): (1/4)^n")
for n in (1,2,3):
    f=0.25**n; print(f"n={n}: f={f:.5f}, plants {math.ceil(math.log(.05)/math.log(1-f))}")
print("== 7. Maize: ear and tassel arithmetic, detasseling a seed parent")
# ASSUMPTION: 1 ear per plant pollinated, 400 kernels per ear, want 20 kg? use 1000 F1 seeds
print("Hand-crossed maize ears needed for 2,000 F1 kernels at 300 kernels set/ear:", math.ceil(2000/300))
print("Plants (seed parent) to bag, if 70% of bagged ears are successfully pollinated:", math.ceil(math.ceil(2000/300)/0.7))
print("Kernels per kg at 300 g/1000 kernels (assumed): ", round(1000/0.3), "->", round(2000*0.3/1000), "kg for 2,000 kernels")
print("Female rows to male rows 4:1 field cross; 100 plants area at 0.3 m x 0.75 m spacing m2:", round(100*0.3*0.75,1))
print("== 8. Bag and tag material counts for a season of 60 crosses")
crosses_n=60; print("Tags:", crosses_n*2, "(one on parent flower, one record card) ; bags:", crosses_n+10, "incl. 10 spare; plus 12 unpollinated-bag controls (20%):", math.ceil(0.2*crosses_n))
print("Pollen-source plants: cross 60 flowers, 5 flowers per pollen plant -> ", math.ceil(60/5), "pollen donor plants")
print("== 9. Time: days between emasculation and receptive stigma (assumptions) - none computed; see text")
print("== 10. Pea: seeds from F1 plants and F2 population")
print("F1 pea plant selfed gives about 30 seeds (assumed); 10 F1 plants -> ", 10*30, "F2 seeds; F2 plants for 3 recessive traits at 95%: 191 (ch04); fits easily")
print("== 11. Apple/pollination cross: not done by seed; see ch06")
print("== 12. Space for F2 and F3 progress: pea at 5 cm in-row, rows 30 cm; plants per m2:", round(1/(0.05*0.3)), "; 300 F2 plants need m2:", round(300/(1/(0.05*0.3)),1))
print("Wheat F2 at 5 cm x 20 cm 100/m2: 400 plants need m2:", 400/100)
print("== 13. Yield of a hybrid advantage lost: F1 mid-parent heterosis h% -> F2 retains half of the heterotic gain (classic model, single-locus, additive dominance): F2 gain = ", "50% of F1 gain")
print("Example: F1 outyields parents by 20%; F2 expected +10% above parents (simple model) [UNVERIFIED]")
