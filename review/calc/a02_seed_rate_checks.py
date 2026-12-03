"""A02 seed-rate and sower-calibration calculations. Run: python3 -I review/calc/a02_seed_rate_checks.py
Source for the core formulas and crop table: Alberta Agriculture, Agdex 100/22-1 (Seeding rate guidance), read 2026-12-03.
Source for the wheat example and 'divide by (1 - loss)' form: University of Minnesota Extension, Seeding rate for small grains, read 2026-12-03.
All assertions must pass; printed tables are copied into the chapter."""
import math
fails = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(name)

def rate_kg_ha(plants_m2, tkw_g, survival):          # Alberta metric formula
    return plants_m2 * tkw_g / survival / 100.0
def rate_lb_ac(plants_ft2, tkw_g, survival):         # Alberta imperial formula
    return plants_ft2 * tkw_g / survival / 10.4

print("== S1 source worked examples (Alberta) ==")
chk("wheat 16/ft2 35 g 0.90 -> 60 lb/ac", rate_lb_ac(16, 35, 0.90), 60, 0.5)
chk("wheat 30/ft2 35 g 0.90 -> 112 lb/ac", rate_lb_ac(30, 35, 0.90), 112, 0.5)
# unit identity: 10.4 lb/ac per (plants/ft2 * g/1000seeds) vs metric
x = rate_kg_ha(16*10.7639, 35, 0.90) / 1.12085   # kg/ha -> lb/ac
chk("metric vs imperial consistency (lb/ac)", x, 60, 0.6)
# Minnesota wheat example
via = 15000*0.95
chk("UMN viable seeds per lb", via, 14250, 0.1)
chk("UMN lb/ac with x1.10 as printed", 1250000*1.10/via, 96.49, 0.01)
print(f"   (strict divide by 1-0.10: {1250000/0.90/via:.2f} lb/ac; printed example uses x1.10)")
chk("UMN seeds/ft2 as printed", 1250000*1.10/43560, 31.56, 0.01)  # check printed '28'
print(f"   NOTE: 1,375,000/43,560 = {1375000/43560:.1f} seeds/ft2, not 28; printed figure 28 is not reproduced")

print("\n== S2 Alberta crop table, seed rate (kg/ha) over survival 0.80-0.90 ==")
crops = {  # name: (plants/m2, tkw_lo, tkw_hi)
 "Wheat hard red":(250,31,38),"Wheat CPS":(250,39,50),"Wheat durum":(210,41,45),
 "Barley 2-row":(210,40,50),"Barley 6-row":(210,30,45),"Oats":(250,30,45),
 "Fall rye":(250,30,35),"Peas":(75,125,300)}
rng = {}
for n,(p,lo,hi) in crops.items():
    a = rate_kg_ha(p, lo, 0.90); b = rate_kg_ha(p, hi, 0.80); rng[n]=(a,b)
    print(f"{n:15s} {p:4d}/m2 TKW {lo}-{hi} g -> {a:5.0f} to {b:5.0f} kg/ha ({a/10:4.1f}-{b/10:4.1f} g/m2)")
# flax: Alberta Table 1 target 300-400 plants/m2, TKW 5-6.5
fa, fb = rate_kg_ha(300,5,0.90), rate_kg_ha(400,6.5,0.80)
print(f"Flax            300-400/m2 TKW 5-6.5 g -> {fa:5.0f} to {fb:5.0f} kg/ha ({fa/10:.1f}-{fb/10:.1f} g/m2)")
rng["Flax"]=(fa,fb)

print("\n== S3 Vol02 hand-broadcast rates (g/m2 -> kg/ha) vs formula range ==")
vol02 = {"Wheat":(15,20,"Wheat hard red"),"Barley":(15,25,"Barley 2-row"),"Oats":(12,20,"Oats"),
         "Fall rye":(12,18,"Fall rye"),"Field peas":(25,35,"Peas"),"Flax":(4,6,"Flax")}
for n,(lo,hi,key) in vol02.items():
    a,b = rng[key]
    print(f"{n:10s} Vol02 {lo*10:4.0f}-{hi*10:4.0f} kg/ha | formula {a:4.0f}-{b:4.0f} | ratio low/low {lo*10/a:.2f}, high/high {hi*10/b:.2f}, mid/mid {(lo+hi)*5/((a+b)/2):.2f}")
chk("Vol02 'one kg sows' wheat 15 g/m2 -> 66.7 m2", 1000/15, 66.7, 0.1)
chk("Vol02 'one kg sows' wheat 20 g/m2 -> 50 m2 (source says 50-65)", 1000/20, 50, 0.1)

print("\n== S4 Vol02 A2 per-100 m2 checks ==")
plants = 100/(0.30*0.75); print(f"potato plants per 100 m2 at 30x75 cm: {plants:.0f}"); chk("potato plants", plants, 444, 1)
print(f"  x 60 g piece = {plants*0.060:.1f} kg (Vol02 25-35 kg)")
print(f"  garlic 12-15 kg per 100 m2 at 25 cloves/m2 = {12000/2500:.1f}-{15000/2500:.1f} g per clove")
print(f"  garlic 15x25 cm spacing -> {1/(0.15*0.25):.1f} cloves/m2")
print(f"  cereal 1.0-1.5 kg/100 m2 = {1.0/100*10000:.0f}-{1.5/100*10000:.0f} kg/ha")

print("\n== S5 Vol02 seed-budget internal consistency ==")
for s,y in ((12,100),(12,200),(25,100),(25,200)):
    print(f"sown {s} g/m2, harvest {y} g/m2 -> {y/s:.1f}-fold, seed share {s/y*100:.0f}%")
print("Vol02 s3.3 says 6-10 fold; Vol02 A2 says 15-40 fold for wheat/oats/barley: inconsistent (C-A02-2)")
print("seed fraction 1/m and with second reserve 2/m:")
for m in (4,5,6,8,10,15,20,40):
    print(f"  m={m:2d}: keep {100/m:5.1f}% ; with second full reserve {200/m:5.1f}% ; left to eat {100-200/m:5.1f}%")

print("\n== S6 germination test uncertainty: Wilson 95% interval ==")
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return (c-h)/d,(c+h)/d
for k,n in ((20,20),(18,20),(16,20),(12,20),(90,100),(80,100),(60,100),(360,400),(180,200)):
    lo,hi = wilson(k,n); print(f"  {k:3d}/{n:3d} = {k/n*100:5.1f}%  95% interval {lo*100:5.1f}-{hi*100:5.1f}%")
lo,hi = wilson(18,20); chk("18/20 lower", lo, 0.699, 0.005); chk("18/20 upper", hi, 0.972, 0.005)
lo,hi = wilson(90,100); chk("90/100 lower", lo, 0.826, 0.005); chk("90/100 upper", hi, 0.945, 0.005)

print("\n== S7 thousand-kernel weight from a counted sample ==")
for res in (1.0, 0.5, 0.1):
    need = res/2/0.02
    print(f"  scale reading step {res} g: mass >= {need:.1f} g for <=2% reading error = {need/35*1000:.0f} seeds at TKW 35 g")
print(f"  100 seeds of TKW 35 g = 3.5 g; +/-0.5 g step = +/-{0.5/3.5*100:.0f}% -> seed rate error equal")
print("  Example: 500 seeds weigh 17.6 g -> TKW =", 17.6/500*1000, "g")

print("\n== S8 hand-broadcast calibration ==")
rate = 20.0 # g/m2
w, v = 3.0, 1.2
print(f"flow = rate*swath*speed = {rate*w*v:.0f} g/s at {w} m swath, {v} m/s ({v*3.6:.1f} km/h)")
area = 10.0; print(f"10 m2 strip at {rate:.0f} g/m2 -> {rate*area:.0f} g total; two crossing passes of {rate*area/2:.0f} g each")
print(f"strip 3 m x 10 m = 30 m2 -> {rate*30:.0f} g ; per 100 m2 -> {rate*100/1000:.1f} kg")
# cup method: bulk density
cup_ml, bulk = 250, 0.78  # bulk density kg/L, ASSUMED example value, must be weighed locally
print(f"cup of {cup_ml} mL at bulk {bulk} kg/L = {cup_ml*bulk:.0f} g -> sows {cup_ml*bulk/rate:.1f} m2 at {rate:.0f} g/m2")
print("tarp test CV: CV% = 100*SD/mean of seed mass (or count) per tray; sample trays in example below")
import statistics as st
trays=[1.9,2.4,2.1,1.6,2.8,2.0,1.7,2.3,2.2,2.5]  # g per 0.1 m2 tray, EXAMPLE DATA invented
m=st.mean(trays); s=st.stdev(trays); print(f"  example trays mean {m:.2f} g sd {s:.2f} -> CV {100*s/m:.0f}%; target mean for 20 g/m2 on 0.1 m2 = 2.00 g")

print("\n== S9 ground-wheel drill calibration ==")
D=0.50; C=math.pi*D; W=1.20; turns=20
A=turns*C*W
print(f"wheel D {D} m -> C {C:.4f} m ; width {W} m ; {turns} turns -> {A:.2f} m2")
chk("area", A, 37.70, 0.01)
for r in (100,):  # kg/ha
    mass = r/10*A   # g  (kg/ha = 0.1 g/m2 *... ) 1 kg/ha = 0.1 g/m2
    print(f"target {r} kg/ha = {r/10:.0f} g/m2 -> collect {mass:.0f} g total, {mass/6:.1f} g per spout (6 spouts)")
    chk("collect", mass, 377.0, 0.5)
# inverse
caught=410; print(f"if {caught} g caught -> {caught/A*10:.1f} kg/ha")
# row spacing
sp=0.20; seeds_m2=250/0.9; print(f"seeds/m2 = 250/0.9 = {seeds_m2:.0f}; per m of row at {sp*100:.0f} cm = {seeds_m2*sp:.1f}")
chk("seed per 100 m row, 100 kg/ha at 20 cm (g)", 100*20/10, 200, 0.01)
print("   independent: row area 100 m x 0.20 m = 20 m2 = 0.002 ha x 100 kg/ha =", 0.002*100*1000, "g")
print("   Alberta imperial: 100 lb/ac, 8 in ->", 100*8/11.5, "g/100 ft ; direct:", 100*(8/12)*100/43560*453.592, "g")

print("\n== S10 dilution of fine seed with a carrier ==")
seed_rate=0.40 # g/m2 EXAMPLE (e.g. fine seed)
for r in (4,9):
    mix=seed_rate*(1+r); print(f"  carrier:seed {r}:1 by mass -> spread {mix:.2f} g/m2 of mix; per 10 m2 strip {mix*10:.1f} g")

print("\n== S11 scarce-seed lower bound ==")
for n,(p,lo,hi) in (("Wheat hard red",(250,31,38)),):
    print(f"  Alberta wheat range 16-30 plants/ft2 = {16*10.7639:.0f}-{30*10.7639:.0f} plants/m2 (table plants/m2 {p})")
low_dens=16*10.7639
print(f"  wheat at low end: {rate_kg_ha(low_dens,34.5,0.85):.0f} kg/ha vs mid {rate_kg_ha(250,34.5,0.85):.0f} -> saves {100*(1-low_dens/250):.0f}%")

print("\nFAILS:", fails); assert not fails
