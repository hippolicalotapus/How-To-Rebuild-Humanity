"""D06 Ch1 calculations: seed moisture, drying water, Harrington rule, germination CI, allele sampling, inbreeding, sowing plan.
Run from repo root: python3 review/calc/D06_seed_calc.py"""
import math
print("== 1. Moisture content, wet basis: MC=(W-D)/W ==")
W,D=100.0,88.0
print(f"sample 100 g fresh, 88 g oven-dry -> MC = {(W-D)/W*100:.1f} %")
print("== 2. Water to remove: m kg at MC1 -> MC2 (wet basis) ==")
def removed(m,mc1,mc2):
    d=m*(1-mc1); return m-d/(1-mc2), d/(1-mc2)
for m,a,b in [(1.0,.12,.06),(1.0,.14,.07),(10.0,.10,.05)]:
    r,f=removed(m,a,b); print(f"{m} kg {a*100:.0f}%->{b*100:.0f}%: remove {r*1000:.1f} g, final mass {f:.4f} kg")
print("== 3. Harrington rules: life multiplier = 2^(dMC[pts]) * 2^(dT/5.6) ==")
for dmc,dT in [(1,0),(4,0),(0,5.6),(0,10),(3,11.2),(5,20)]:
    print(f"MC drop {dmc} pts, temp drop {dT} C -> x{2**dmc*2**(dT/5.6):.2f}")
print("   (valid only MC 5-14 %, 0-50 C, orthodox seed; rule of thumb)")
print("== 4. Germination test 95% CI (normal approx), n seeds ==")
for p in (0.95,0.90,0.80,0.50):
    for n in (100,200,400):
        se=math.sqrt(p*(1-p)/n); print(f"p={p:.2f} n={n}: SE={se*100:.2f} pts, 95% +/-{1.96*se*100:.1f} pts")
print("== 5. Gametes/plants to capture an allele of freq q with prob P ==")
for q,P in [(0.05,0.95),(0.05,0.99),(0.10,0.95),(0.02,0.95)]:
    g=math.log(1-P)/math.log(1-q); print(f"q={q} P={P}: gametes >= {g:.2f} -> {math.ceil(g)}; outcrossing plants (2 gametes each) {math.ceil(g/2)}; full selfer plants (1 effective) {math.ceil(g)}")
print("== 6. Inbreeding per generation dF=1/(2Ne); Ne=4NmNf/(Nm+Nf); F_t=1-(1-dF)^t ==")
for Nm,Nf in [(25,25),(10,40),(5,5),(1,49),(50,50)]:
    ne=4*Nm*Nf/(Nm+Nf); dF=1/(2*ne); print(f"Nm={Nm} Nf={Nf}: Ne={ne:.1f}, dF={dF*100:.2f} %/gen, F after 10 gen={100*(1-(1-dF)**10):.1f} %")
print("== 7. Sowing plan: seeds = plants_wanted/(germ*field_emergence_fraction) ==")
def seeds(N,g,e): return N/(g*e)
for N,g,e in [(60,0.85,0.8),(60,0.60,0.8),(60,0.30,0.7)]:
    print(f"want {N} plants, germ {g:.0%}, emergence {e:.0%}: sow {math.ceil(seeds(N,g,e))} seeds")
print("== 8. Seed mass from thousand-seed weight (TSW) ==")
for tsw,n in [(40,50000),(3,20000),(250,1000)]:
    print(f"TSW {tsw} g, {n} seeds -> {tsw*n/1000:.1f} g")
print("== 9. Packet size to keep germination test + reserve ==")
n_total=400+500; print("test 400 + 500 reserve =",n_total,"seeds")
