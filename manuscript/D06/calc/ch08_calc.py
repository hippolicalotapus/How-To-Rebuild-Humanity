"""D06 ch08: soil fertility and nutrient budgets. Inputs marked ASSUMPTION are illustrations.
Per-tonne concentrations from central-alberta-library Vol 2 Ch 6 section 5.9 (+-50 percent, approx);
manure analysis from development/A02 soil-fertility draft section 8.2 (Manitoba beef manure report, as cited there).
Run: python3 ch08_calc.py > ch08_calc.out.txt"""
import math
print("== 1. Removal per hectare = yield x concentration (kg/ha); mid-values of Vol 2 Ch 6 5.9")
conc={"wheat grain":(22.5,3.5,4.5),"barley/oats grain (N ASSUMPTION)":(19,3.5,4.5),"potatoes":(3.5,0.55,4.5),"hay":(20,2.5,17.5),"pea grain (N 36, P 2.8, K 10 ASSUMPTION)":(36,2.8,10)}
for name,y in (("wheat grain",1.5),("wheat grain",2.0),("wheat grain",3.0),("potatoes",15),("hay",3.0),("barley/oats grain (N ASSUMPTION)",2.2),("pea grain (N 36, P 2.8, K 10 ASSUMPTION)",1.5)):
    n,p,k=conc[name]; print(f"  {name} {y} t/ha: N {y*n:.1f}  P {y*p:.1f}  K {y*k:.1f}")
print("  wheat N cross-check: protein/5.7 -> kg N/t:", {pr:round(pr*10/5.7,1) for pr in (11,13,14)})
print("  pea N cross-check: protein/6.25 at 21-24 percent:", round(210/6.25,1), "to", round(240/6.25,1), "kg N/t")
print("  straw at ASSUMPTION 6 N, 1 P, 12 K per t, 2 t/ha leaving:", 2*6, 2*1, 2*12)

print("== 2. Manure (Manitoba mean: total N 5.29, first-year available 1.90, P 1.02, K 5.22 kg/t)")
N,Av,P,K=5.29,1.90,1.02,5.22
print("  first-year share by table:", f"{Av/N:.1%}", "; by formula (0.25 organic + 0.75 ammonium; ammonium 0.77):", f"{(0.25*(N-0.77)+0.75*0.77)/N:.1%}")
print(f"  Vol 2 Ch 6 dose 25 t/ha: total N {25*N:.0f}, available {25*Av:.0f}, P {25*P:.1f}, K {25*K:.0f}")
print(f"  P-based rate to replace a 15 t/ha potato crop (P 8.25): {8.25/P:.1f} t/ha -> available N {8.25/P*Av:.1f}, K {8.25/P*K:.0f}")
print(f"  N-based rate to supply 60 kg available N: {60/Av:.1f} t/ha -> P applied {60/Av*P:.1f} kg/ha = {60/Av*P/8.25:.1f} potato crops of P")
print("  sample spread (2.7 to 8.5 kg N/t): a 25 t dose gives", round(25*2.7), "to", round(25*8.45), "kg total N")
print("  barrow arithmetic: 0.15 m3 x 500 kg/m3 (ASSUMPTION) = ", 0.15*500, "kg; 25 t/ha =", round(25000/75), "barrows/ha;", round(25000/75/100,1), "per 100 m2")
print("  one cow's winter manure 4.5 t:", f"N {4.5*N:.1f}  P {4.5*P:.1f}  K {4.5*K:.1f} kg")

print("== 3. Compost mixing and dose")
def x(T,b,g): return (T/g-1)/(1-T/b)
for nm,b,g in (("straw 80 + bedded manure 25",80,25),("straw 80 + kitchen scraps 17",80,17),("straw 80 + poultry droppings 8",80,8),("leaves 60 + grass 20",60,20)):
    xx=x(27.5,b,g); chk=(xx+1)/(xx/b+1/g); print(f"  {nm}: {xx:.2f} kg dry brown per kg dry green, check C:N {chk:.1f}")
print("  compost at 600 kg/m3 (ASSUMPTION), 1.5 kg P/t, 7.5 kg N/t (Vol 2 Ch 6 mid):")
for cm in (0.1,0.2,0.5,2,5):
    m3=cm/100*10000; t=m3*0.6; print(f"   {cm} cm: {m3:.0f} m3/ha, {t:.0f} t/ha, N {t*7.5:.0f}, P {t*1.5:.0f} kg/ha")
for pneed in (8,20):
    t=pneed/1.5; print(f"  replace {pneed} kg P/ha: {t:.1f} t compost = {t/0.6:.1f} m3 = {t/0.6/10000*100:.2f} cm; 2 cm is {120*1.5/pneed:.0f}x, 5 cm {300*1.5/pneed:.0f}x")
print("  per 100 m2 bed: 0.5 cm = ", 100*0.005*1000, "L =", 100*0.005*0.6*1000, "kg; 2 cm =", 100*0.02*1000, "L")

print("== 4. Legume nitrogen")
fix=54.0
for y in (1.5,2.0,2.418):
    for pct in (3.4,3.6,3.8):
        rem=y*1000*pct/100; print(f"  peas {y} t/ha at {pct}% N: removed {rem:.0f}, fixed {fix}, net {fix-rem:+.0f}")
print("  break-even seed yield at 3.6% N:", round(fix/0.036), "kg/ha")
print("  ley or green manure plough-down 40/80/120 kg N/ha, ASSUMPTION; fixation falls if soil N above ~34 kg/ha (Saskatchewan note)")

print("== 5. Rotation balance, Plan B five fields of 1 ha (kg/ha of rotation per year)")
yld={"potato":15,"barley":2.2,"ley":3.0,"wheat":1.8,"pea":1.5}
Nc={"potato":3.5,"barley":19,"ley":20,"wheat":22.5,"pea":36}
Pc={"potato":0.55,"barley":3.5,"ley":2.5,"wheat":3.5,"pea":2.8}
Kc={"potato":4.5,"barley":4.5,"ley":17.5,"wheat":4.5,"pea":10}
dep,loss,ret=5.0,20.0,0.75
ley_fix,pea_fix=80.0,54.5
def run(variant,loss=loss,ley_fix=ley_fix):
    out_n=out_p=out_k=0; 
    for c in ("potato","barley","wheat","pea"):
        out_n+=yld[c]*Nc[c]; out_p+=yld[c]*Pc[c]; out_k+=yld[c]*Kc[c]
    hay_off = variant=="B"
    if hay_off:
        out_n+=yld["ley"]*Nc["ley"]; out_p+=yld["ley"]*Pc["ley"]; out_k+=yld["ley"]*Kc["ley"]
    if variant=="A": mt=25.0
    elif variant=="B": mt=0.9*4.5
    else: mt=0.0
    in_n=5*dep+ley_fix+pea_fix+mt*N*ret
    in_p=mt*P; in_k=mt*K
    out_n+=5*loss
    return (in_n/5,out_n/5,(in_n-out_n)/5,(in_p-out_p)/5,(in_k-out_k)/5,mt)
for v,lab in (("A","25 t/ha manure on potatoes, ley ploughed in (forage not accounted)"),("B","closed farm, ley cut for hay, 0.9 cow, 4.05 t manure"),("C","no animals, ley ploughed in")):
    a=run(v); print(f"  {v}. {lab}: N in {a[0]:.1f} out {a[1]:.1f} net {a[2]:+.1f} | P net {a[3]:+.1f} | K net {a[4]:+.1f} (straw returned; ASSUMPTION)")
    for lo,lf,name in ((0,80,"no loss term"),(20,40,"low ley N"),(20,120,"high ley N")):
        b=run(v,loss=lo,ley_fix=lf); print(f"       {name}: N net {b[2]:+.1f}")
print("  forage check: cow needs 3.34 t stored hay (A02 livestock chapter as cited in A02 soil draft); ley 3 t/ha on 1 ha ->", round(3/3.34,2), "cow; five cows need", round(5*3.34/3,1), "ha of hay")
for h in (2,3,4): print(f"   ley {h} t/ha carries {h/3.34:.2f} cow")
print("  N deficit closure for C: 25.9 kg N/ha x 5 ha =", round(25.9*5), "kg/yr =", round(25.9*5/N,1), "t manure at 5.29 kg/t")

print("== 6. How long can the soil cover a deficit?")
def stock(bd,depth,nfrac): return bd*1000*depth*10000*nfrac
for bd,d,nf in ((1.2,0.15,0.003),(1.1,0.15,0.002),(1.3,0.15,0.004)):
    print(f"  bulk density {bd}, depth {d} m, N {nf:.2%}: {stock(bd,d,nf):.0f} kg N/ha")
S=stock(1.2,0.15,0.003)
for dfc in (10,30,40,80):
    # linear stock loss
    left=S-dfc*50; print(f"  deficit {dfc}/yr: after 50 y {left:.0f} kg left ({left/S:.0%}); years to exhaust {S/dfc:.0f}; to halve {S/2/dfc:.0f}")
print("  mineralisation at 2%/yr: start", S*0.02, "end after 30/yr x 50 y:", (S-1500)*0.02)
print("  P pool ASSUMPTION 30-60 kg/ha at removal 6.8/yr:", round(30/6.8,1), "to", round(60/6.8,1), "years")
print("  P removal per ha-year under C:", 5.3, "-> years of a 30-60 kg pool:", round(30/5.3,1), round(60/5.3,1))

print("== 7. Bone phosphorus")
Pm=6*30.974; Hap=10*40.078+6*(30.974+4*15.999)+2*(15.999+1.008)
print(f"  hydroxyapatite P fraction {Pm/Hap:.3f}")
for sk in (0.10,0.14):
    for ash in (0.25,0.35):
        for pf in (0.13,0.17):
            a=500*sk*ash; print(f"   skeleton {sk:.0%}, ash {ash:.0%} of fresh, P {pf:.0%}: ash {a:.1f} kg, P {a*pf:.2f} kg")
print("  garden dose 25 to 50 g/m2 at 17% P:", 25*0.17, 50*0.17, "g P/m2 =", 25*0.17*10, 50*0.17*10, "kg P/ha per 3 y =", round(25*0.17*10/3,1), round(50*0.17*10/3,1),"/yr")
print("  field dose 100-200 kg bone meal/ha per 3-5 y at 12% P:", round(100*0.12/5,1), "to", round(200*0.12/3,1), "kg P/ha/yr")

print("== 8. Liming (Vol 2 Ch 6 5.6: 200-300 g/m2 for pH 5-5.5, top 10-15 cm)")
for g in (200,300):
    print(f"  {g} g/m2 = {g*10:.0f} kg/ha = {g/1000:.2f} kg/m2; bed of 100 m2: {g*100/1000:.0f} kg; per 1 ha {g*10/1000:.1f} t")
soil_mass_t=0.15*10000*1.2
print("  top 15 cm at 1.2 t/m3 =", soil_mass_t, "t/ha; 2.5 t lime/ha is", f"{2.5/soil_mass_t:.3%}", "by mass")
print("  neutralising value relative to CaCO3 (stoichiometry, mass of oxide or hydroxide per mass of CaCO3 neutralised):", {"CaO quicklime":round(56.08/100.09,3),"Ca(OH)2 slaked":round(74.09/100.09,3)})
print("  equal neutralising mass: quicklime needed per 1 kg CaCO3 =", round(56.08/100.09,2), "kg; slaked lime", round(74.09/100.09,2),"kg")
print("  ASSUMPTION ash neutralising value 25-50% of CaCO3; ash 100-200 g/m2 =", 100*0.25, "to", 200*0.5, "g CaCO3-equiv/m2")
print("  limiting by fineness: lime reacts only in top layer mixed in; 2.5 t/ha over 10 cm is", round(2.5/(0.10*10000*1.2)*100,3), "% of soil mass")

print("== 9. Salt check arithmetic (mass balance; no source)")
for tds in (500,1000,2000):
    for depth in (0.1,0.3):
        print(f"  water {tds} mg/L (= g/m3) applied {depth*1000:.0f} mm: salt added {tds*depth:.0f} g/m2 = {tds*depth*10:.0f} kg/ha")
print("  concentration factor in soil water = applied depth / drainage depth; to keep CF <= 3 drain at least", f"{1/3:.0%}", "of applied (leaching fraction)")
print("  manure salt: Manitoba EC 1.7 to 18.7 (units not stated in the extract) -> no conversion attempted")

print("== 10. Trial strip power: SE of paired difference = CV x sqrt(2/n); detect when difference > 2 SE")
for cv in (0.10,0.15,0.25):
    print(f"  CV {cv:.0%}: " + "  ".join(f"n={n}: {2*cv*math.sqrt(2/n):.0%}" for n in (1,2,4,8)))

print("== 11. Phosphorus build-up under N-based manure (25 t/ha = 25.5 kg P) against potato removal 8.25 kg P")
for yrs in (1,3,5,10):
    print(f"  {yrs} y, manure every year, potatoes every year: surplus {yrs*(25*P-8.25):.0f} kg P/ha; manure every third year, potatoes every year: {yrs*(25*P/3-8.25):.0f}")
print("== 12. Labour: 53 barrows for 4 t; 333 for 25 t; compost 2 cm over 100 m2 = ", 100*0.02, "m3 =", 100*0.02*1000/ (0.05*1000), "barrows of 50 L")
