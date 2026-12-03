"""A10 Ch2 supplement C: re-run of Vol10 Ch2 s6.1, s7, s9 arithmetic. Pure stdlib."""
import math
print("== 1. Pattern allowance and casting mass ==")
for m,s in [("Aluminium",1.3),("Brass/bronze",1.5),("Grey iron",1.0),("Cast steel",2.0)]:
    print(f"{m}: 200 mm part -> pattern {200*(1+s/100):.2f} mm; 100 mm -> {100*(1+s/100):.2f}")
dens={"Tin":7300,"Lead":11340,"Aluminium":2700,"Brass":8500,"Bronze":8800,"Copper":8960,"Grey iron":7200,"Steel":7850}
# cylinder 60 mm dia x 100 mm long finished casting
v=math.pi*0.03**2*0.100
print(f"Cylinder 60x100 mm volume {v*1e6:.1f} cm3")
for k,d in dens.items(): print(f"  {k}: mass {v*d:.3f} kg; melt incl 30% gating allowance (ASSUMPTION) {v*d*1.3:.3f} kg")
print("Thermal expansion dL = a*L*dT, L=10 m, dT=50 K")
for k,a in [("iron",12e-6),("copper",17e-6),("brass",19e-6),("glass",8.5e-6)]:
    print(f"  {k}: {a*10*50*1000:.2f} mm")
print("Heat to warm 1 kg from 20 to 100 C (kJ):")
for k,c in [("water",4186),("wood",1700),("stone",850),("iron",450),("copper",385)]:
    print(f"  {k}: {c*80/1000:.1f} kJ")
print("Wall loss, 1 m2, dT 20 K, W = k*A*dT/d, d=0.3 m")
for k,c in [("straw bale",0.06),("dry wood",0.135),("brick",0.8),("stone",2.5)]:
    print(f"  {k}: {c*20/0.3:.1f} W")
print("\n== 2. Brick and mortar ==")
for nm,m,f in [("length",245,220),("width",120,110),("height",80,70)]:
    print(f"  {nm}: mould {m} finished {f} total linear shrink {100*(1-f/m):.1f} %")
print("  BIA sources: drying 2-4 %, firing 2.5-4 % -> total 4.5-8 % (sum is arithmetic). Mould for finished 220 at 8 %:", round(220/(1-0.08),1))
L,W,H,j=0.22,0.11,0.07,0.01
n=1/((L+j)*(W+j)*(H+j)); bv=n*L*W*H
print(f"  Bricks per m3 wall (10 mm joints): {n:.0f}; mortar per m3 wall {1-bv:.3f} m3")
for r in (2,3):
    # assumption: lime putty fills sand voids, mortar volume ~ sand volume (yield 1.0)
    mort=1-bv; sand=mort*r/(1+r*0.0)  # parts basis below
    sand_vol=mort*1.0; putty=sand_vol/r
    print(f"  1:{r}: sand {sand_vol:.3f} m3, putty {putty:.3f} m3 per m3 wall (+25 % waste: sand {sand_vol*1.25:.3f}, putty {putty*1.25:.3f})")
print("\n== 3. Wood density vs weight ==")
for nm,d in [("ash",650),("birch",600),("tamarack",550),("spruce",400),("aspen",430)]:
    print(f"  {nm}: {d} kg/m3 -> 1 m3 stack-free solid; 0.1x0.1x1 m post {d*0.01:.1f} kg")
print("\n== 4. Rope ==")
print("  Required breaking strength B = load*SF/eff. eff: bowline 0.60-0.66, clove 0.60, sheet bend 0.50, eye splice 0.95 (IGKT chart rough; Strathclyde bowline 0.62-0.66)")
for load in (100,):
    for nm,e in [("bowline",0.60),("clove",0.60),("sheet bend",0.50),("eye splice",0.95)]:
        for sf in (5,10):
            print(f"  load {load} kgf {nm} SF {sf}: need rope B >= {load*sf/e:.0f} kgf")
print("  Double count: rule 'working load 1/5 of breaking' already includes knot loss only if SF>=5 and eff>=0.6 gives 3.0 net margin:", round(5*0.6,2), " and with eff 0.5:", round(5*0.5,2))
print("  Lifting SF10 with bowline 0.6: net margin on rope itself", round(10*0.6,2))
print("  Trucker's hitch ideal MA 3:1; with 2 sheave-less turns real MA ~2:1 (ASSUMED, test with spring balance)")
print("  Capstan T_hold/T_load = exp(mu*theta). Values for mu 0.1-0.7 (Wikipedia table; materials NOT sourced)")
for mu in (0.1,0.2,0.3,0.5):
    print(f"   mu {mu}: round turn (2pi) {math.exp(mu*2*math.pi):.1f}; +2 half hitches (~4pi total) {math.exp(mu*4*math.pi):.1f}")
print("  Whipping length = rope diameter. 12 mm rope: 12 mm.")
print("\n== 5. Joints ==")
for t in (50,75,100,150):
    print(f"  timber {t} mm thick: tenon {t/3:.1f} mm; remaining each cheek {(t-t/3)/2:.1f} mm")
print("  Mortise depth: through = timber width w; blind = 2w/3: w=100 -> 100 / 66.7 mm")
print("  Draw-bore offset 2-3 mm; 1 mm oversize tenon splits mortise (rule)")
print("\n== 6. Seed rates ==")
def sr(pl,tkw,surv): return pl*tkw/surv/100  # Alberta Agdex 81, kg/ha
crops=[("Hard red wheat",250,31,38),("Barley",210,40,50),("Oats",250,30,45),("Fall rye",250,30,35),("Field peas",75,125,300),("Flax",350,5,6.5)]
print("  Alberta: kg/ha = plants/m2 * TKW(g) / survival / 100; survival 0.85 cereals; peas/flax 0.85 ASSUMED")
for nm,pl,a,b in crops:
    lo,hi=sr(pl,a,0.85),sr(pl,b,0.85)
    print(f"  {nm}: {lo:.0f}-{hi:.0f} kg/ha = {lo/10:.1f}-{hi/10:.1f} g/m2 -> 1 kg sows {10000/lo:.0f}-{10000/hi:.0f} m2")
print("  Vol10 table g/m2: wheat 15-20, barley 15-25, oats 12-20, rye 12-18, peas 25-35, flax 4-6; 1 kg sows 1000/g")
for nm,lo,hi in [("wheat",15,20),("barley",15,25),("oats",12,20),("rye",12,18),("peas",25,35),("flax",4,6)]:
    print(f"   {nm}: 1 kg sows {1000/hi:.0f}-{1000/lo:.0f} m2; = {lo*10}-{hi*10} kg/ha")
print("  Vol10 'kg seeds this many m2' wheat 50-65: exact 50-66.7; barley 40-65: 40-66.7; oats 50-80: 50-83; rye 55-80: 55.6-83; peas 30-40: 28.6-40; flax 160-250: 166.7-250")
print("  Alberta fall rye page: 55-60 lb/ac =", round(55*1.12085,1), "-", round(60*1.12085,1), "kg/ha")
print("  Manitoba example 28/ft2 x 39 g: 130 lb/ac =", round(130*1.12085), "kg/ha; metric equiv 28*10.764=301 pl/m2")
print("  Germination correction: rate x (1/germ). Vol10 'plus one third' = 75 % germ exactly:")
for g in (0.8,0.75,0.7,0.6,0.5): print(f"   germination {g:.0%}: multiply by {1/g:.2f} (+{(1/g-1)*100:.0f} %)")
print("  Test: 100 seeds germination count; 100 x germinated/100.")
print("\n== 7. Spacing and plant counts per ha ==")
for nm,a,b in [("potato garden",0.30,0.75),("potato field low",0.30,0.75),("potato field wide",0.40,0.90),("carrot 4cm,rows 30cm",0.04,0.30),("onion 10cm rows 30",0.10,0.30),("cabbage 45cm sq",0.45,0.45),("squash 1 m sq",1.0,1.0)]:
    n=10000/(a*b); print(f"  {nm}: {n:.0f} plants/ha, {a*b:.3f} m2 each")
for piece in (43,57):
    for a,b in [(0.30,0.75),(0.40,0.90),(0.25,0.91)]:
        n=10000/(a*b); print(f"  seed piece {piece} g, {a*100:.0f}x{b*100:.0f} cm: {n:.0f}/ha -> {n*piece/1000:.0f} kg/ha")
print("  USU: 1.5 oz 36in rows 10in in-row 1630 lb/ac =", round(1630*1.12085), "kg/ha; check:", round(10000/(0.254*0.9144)*0.04252))
print("  Vol10 potato seed 1500 kg/ha implies plants/ha at 43 g:", round(1500/0.043), "= spacing area", round(10000/(1500/0.043),3), "m2")
print("  Vol10 potato yield 15000 kg/ha = 1.5 kg/m2 (hand scale 1.5-3 kg/m2 consistent, low end). yield:seed =", 15000/1500)
print("  Grain seed use 110 kg/ha vs yield 1500: ratio", round(1500/110,1), ":1; vs 15-20 g/m2 broadcast =150-200 kg/ha")
print("  Net yield after seed: 1500-110 =", 1500-110, "kg/ha; wheat 1000-1350 net", 1000-110, 1350-110)
print("  Cereal hand yield 0.10-0.20 kg/m2 =", 1000, "-", 2000, "kg/ha; village grain 1500 within")
print("  Potato 1.5-3 kg/m2 =15000-30000 kg/ha; village 15000 at low end")
print("  Peas 0.08-0.15 =800-1500 kg/ha; village 1000 within")
print("  Clover seed: 300-400 kg/ha seed crop, sown 10-12 kg/ha: area sown", round(300/12), "-", round(400/10), "ha; Vol10 ~30 ha")
print("  1 ha seed field red clover 8-10 kg/ha:", 300/10, "-", 400/8)
print("  Rain: 25 mm = 25 L/m2; per ha", 25*10000/1000, "m3; garden 100 m2:", 2500, "L")
print("  Hay 2-4 t/ha per cut = 0.2-0.4 kg/m2; hay dry per animal needs not here")
print("\n== 8. Cropland A = E*365*L/(Y*d) cross-check with seed removed ==")
E,L,d=2400,1.375,3400
for Y in (1000,1350,1500):
    for seed in (0,110):
        Yn=Y-seed; print(f"  Y {Y} seed {seed}: net {Yn}; A {E*365*L/(Yn*d):.3f} ha per person (all-wheat)")
