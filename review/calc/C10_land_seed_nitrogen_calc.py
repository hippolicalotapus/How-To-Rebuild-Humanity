"""C10 Ch1 calc: land, seed and nitrogen budget without purchased inputs.
All [A] inputs are assumptions flagged in the chapter. Run: python3 C10_land_seed_nitrogen_calc.py"""
LB=0.45359237; AC=0.40468564224
BU_KG=60*LB                      # 60 lb bushel (wheat and pea), exact
BUAC_KGHA=BU_KG/AC              # kg/ha per bu/ac
print(f"1 bu = {BU_KG:.4f} kg; 1 bu/ac = {BUAC_KGHA:.3f} kg/ha")
wheat=51.8*BUAC_KGHA; pea=41.7*BUAC_KGHA   # Alberta 2014 provincial averages (source: Alberta Ag page)
print(f"Wheat 51.8 bu/ac = {wheat:.0f} kg/ha; pea 41.7 bu/ac = {pea:.0f} kg/ha")
# energy need
KCAL_DAY=2000; LOSS=0.10; KW=3400; KP=3400  # [A]
need_kcal=KCAL_DAY*365
grain_net=need_kcal/KW; grain_gross=grain_net/(1-LOSS)
print(f"Need {need_kcal:,} kcal/yr = {grain_net:.1f} kg grain; with 10% store loss {grain_gross:.1f} kg")
# seed rate
def seed_rate(plants_m2,tkw_g,germ,surv): return plants_m2*tkw_g/1000/(germ*surv)*10
for g in (0.95,0.90,0.80,0.70,0.60):
    print(f"seed rate wheat 250 pl/m2 TKW38 germ {g:.2f} surv0.8: {seed_rate(250,38,g,0.8):.0f} kg/ha")
SEED=seed_rate(250,38,0.90,0.8)
print("base seed rate",round(SEED,1))
# land per person, grain only, single-crop-year area (A) and rotation-expanded
def area_per_person(yld,seed=SEED,need=grain_gross):
    return need/(yld-seed)
for y in (wheat,2500,2000,1500,1000,600):
    a=area_per_person(y)
    print(f"yield {y:6.0f} kg/ha: net {y-SEED:6.0f}; cropped ha/person {a:.3f}; seed share {SEED/y*100:4.1f}%; "
          f"in 1:1 rotation {2*a:.3f}; in 2:1 (wheat,wheat,pea) wheat 2/3 {a*1.5:.3f}")
# Seed return ratio
for y in (wheat,2000,1000,600): print(f"seed return ratio at {y:.0f}: {y/SEED:.1f}:1")
# N model
S0=4500.0; m=0.02; r=0.6; NF_W=0.020; NHI=0.75; NF_P=0.035
def run(rot, years=30, S0=S0, m=m, r=r, ymax_w=wheat, ymax_p=pea, manure_N=0.0):
    """Annual ledger. S = soil organic N pool (kg N/ha). Each year:
    avail = S*m*r (mineralised and recovered) + 0.5*(previous legume residue N) + 0.5*manure_N
    S_new = S - S*m + cereal residue N + 0.5*legume residue N + 0.5*manure_N
    (half of legume residue and of manure is treated as available that year / next, half enters S)."""
    S=S0; prev_leg=0.0; out=[]
    for t in range(years):
        crop=rot[t%len(rot)]
        avail=S*m*r+0.5*prev_leg+0.5*manure_N
        dS=-S*m+0.5*manure_N; leg=0.0
        if crop=='W':
            Umax=ymax_w*NF_W/NHI; U=min(Umax,avail); Y=U*NHI/NF_W
            dS+=U*(1-NHI)
        else:
            U=ymax_p*NF_P/NHI; Y=ymax_p
            leg=U*(1-NHI); dS+=0.5*leg
        S+=dS; prev_leg=leg
        out.append((t+1,crop,Y,S,avail))
    return out
def show(name,rot,**k):
    o=run(rot,**k)
    print(f"\n{name}: mean wheat yield kg/ha by decade, and S at end of year 10/20/30")
    for lo,hi in ((1,10),(11,20),(21,30)):
        w=[x[2] for x in o if x[1]=='W' and lo<=x[0]<=hi]
        print(f"  yrs {lo:2d}-{hi:2d}: mean wheat {sum(w)/len(w):6.0f} kg/ha ({sum(w)/len(w)/wheat*100:3.0f}%)  S(end)={o[hi-1][3]:6.0f}")
    return o
show("Continuous wheat",['W'])
show("Wheat-pea 1:1",['W','P'])
show("Wheat-wheat-pea",['W','W','P'])
show("Wheat-pea with 30 kg N/ha/yr manure",['W','P'],manure_N=30)
# sensitivity of year-1 wheat yield to m, r
print("\nYear-1 N-limited wheat yield (kg/ha) vs m x r (S0=4500)")
for mm in (0.01,0.02,0.03):
    print(mm,[round(min(wheat,4500*mm*rr*NHI/NF_W)) for rr in (0.4,0.6,0.8)])
# manure: N per animal needed
print("\nManure N needed 30 kg N/ha over 1 ha:",30,"kg N; at 5 kg N per tonne fresh manure [A] ->",30/5,"t/ha")
# seed reserve
for ha in (0.5,1,2,5): print(f"seed reserve for {ha} ha: {ha*SEED:.0f} kg wheat (one sowing, germ 0.90)")
# pea
print("pea grain N removal kg/ha:",round(pea*NF_P,1),"; wheat grain N removal:",round(wheat*NF_W,1))
print("pea total uptake:",round(pea*NF_P/NHI,1),"; fixed at 80%:",round(0.8*pea*NF_P/NHI,1))
print("source pea 2000 lb/A seed -> 30 lb N/A residue, 15 available:",round(30*1.12085,1),round(15*1.12085,1))

# Mixed wheat+pea 1:1 rotation: persons fed per hectare of rotation land
PEA_SEED=200.0  # kg/ha [A]
def persons_per_ha_rotation(yw, yp, kcal_w=3400, kcal_p=3400, loss=0.10):
    net_w=yw-SEED; net_p=yp-PEA_SEED
    kcal=(net_w*kcal_w+net_p*kcal_p)*(1-loss)   # per 2 ha
    return kcal/2/need_kcal
print("\nPersons fed per ha of 1:1 wheat-pea rotation land (energy only, 2000 kcal/d, 10% loss):")
for lbl,yw,yp in (("N-sufficient",wheat,pea),("N-limited yrs1-10",2389,pea),("yrs21-30",1998,pea),("both crops 60% of Alberta avg",0.6*wheat,0.6*pea),("both 35%",0.35*wheat,0.35*pea)):
    pp=persons_per_ha_rotation(yw,yp)
    print(f"  {lbl:32s} wheat {yw:5.0f} pea {yp:5.0f}: {pp:5.2f} persons/ha -> {1/pp:5.3f} ha/person; family of 5: {5/pp:5.2f} ha")
