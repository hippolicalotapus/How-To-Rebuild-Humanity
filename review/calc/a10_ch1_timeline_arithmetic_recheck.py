"""A10 Ch1 supplement: re-run of Vol10 Ch1 Parts 17, 20, 21, 32, 34 arithmetic. stdlib only.
Run: python3 a10_ch1_timeline_arithmetic_recheck.py [outdir_for_svg]"""
import math, sys, os, datetime, itertools
OUT = sys.argv[1] if len(sys.argv) > 1 else None

print("== T1 Days of food (Part 21.1) ==")
stores=29.3e6; N=100; r=2400
d=stores/(N*r); print(f"days = {stores:.3g}/({N}x{r}) = {d:.1f}; at 75% ration {stores/(N*r*.75):.1f}")
need=N*r*335; print(f"kcal needed for 335 d = {need/1e6:.1f} M; shortfall {(need-stores)/1e6:.1f} M")
print(f"ration fraction = {d:.1f}/335 = {d/335*100:.1f}%")
print(f"shortfall in wheat-equiv (3,400 kcal/kg) = {(need-stores)/3400:,.0f} kg; in deer (66,000 kcal) = {(need-stores)/66000:,.0f}")
print(f"50 deer = {50*66000/1e6:.2f} M kcal = {50*66000/(N*r):.1f} days")
print("days of food by stores (M kcal) for 30 and 100 people at 2,400 and 2,260:")
for P in (30,100):
    for ration in (2400,2260):
        print(f" P={P} ration={ration}: ", ", ".join(f"{s}M->{s*1e6/(P*ration):.0f}d" for s in (5,10,20,29.3,50)))

print("== T2 Crop-loss ladder (Part 41.1 cross-check, reserve 80 d) ==")
annual=N*r*365; reserve=N*r*80
print(f"annual need {annual/1e6:.1f} M; reserve 80 d = {reserve/1e6:.2f} M ({reserve/annual*100:.1f}% of year)")
print(f"300 people, 80 d reserve = {300*r*80/1e6:.1f} M kcal = {300*r*80/3400:,.0f} kg wheat-eq")
print(f"max loss covered at full ration = {reserve/annual*100:.1f}%")
for L in (.10,.25,.50,.75):
    ration=(1-L)+reserve/annual
    print(f" loss {L*100:.0f}% -> sustainable ration {min(ration,1)*100:.0f}% ({ration*r:.0f} kcal/p/d)")

print("== T3 Labour budget (Part 20.2/20.3) ==")
tasks={"fields":1300,"livestock":450,"firewood":400,"water":250,"preservation":650,"hunting":250,"building":550,"crafts":350,"health/teach":450,"governance":250}
tot=sum(tasks.values()); cap=18.2*290
print(f"sum {tot}; capacity 18.2 AE x 290 = {cap:.0f}; share {tot/cap*100:.1f}%")
for k,v in tasks.items(): print(f" {k}: {v} = {v/tot*100:.1f}% of total")
print(f"82% of capacity = {.82*cap:.0f}; kitchen saving = {tot-.82*cap:.0f} pd = {(tot-.82*cap)/650*100:.0f}% of the 650 pd preservation/cooking/milling line")
seas={"spring":19,"summer":29,"autumn":28,"winter":24}
print("season shares sum",sum(seas.values()),{k:round(v/100*tot) for k,v in seas.items()})
print(f"pd per cord: 400 pd / 15-20 cords = {400/20:.1f}-{400/15:.1f} pd per cord")
print(f"cropland per person: 11 ha/30 = {11/30:.3f} ha; 28 ha/100 = {28/100:.3f} ha; calorie crops 6.1/30 = {6.1/30:.3f} ha")
k=30*2260*365; print(f"30 people x 2,260 x 365 = {k/1e6:.1f} M kcal; on 6.1 ha = {k/6.1/1e6:.2f} M kcal/ha = {k/6.1/3400:,.0f} kg/ha wheat-equiv")
print(f"births at 3.33%/yr: 30 -> {30*.0333:.1f}; 150 -> {150*.0333:.1f}; 600-900 -> {600*.0333:.0f}-{900*.0333:.0f}")

print("== T4 Grain, garden and seed (Part 17.1, 32.1) ==")
print(f"250 kg x 3,400 = {250*3400:,} kcal ({250*3400/950000*100:.0f}% of 950,000); 250/365 = {250/365:.3f} kg/d")
print(f"450,000 kcal / 180 d = {450000/180:.0f} kcal/d; 100 kg wheat = {100*3400:,} kcal (Vol10 says ~330,000)")
print(f"garden: 684,000/0.85 = {684000/.85:,.0f} before loss; net kcal per m2 = {684000/950:.0f}; area for 950,000 = {950000/684000*950:.0f} m2; family of 4 = {4*950000/684000*950/1e4:.2f} ha")
print(f"250 kg cereal x 100 people = {250*100:,} kg; 14 ha x 1,500 = {14*1500:,} kg; x 1,000 = {14*1000:,} kg; area needed at 1,500 = {25000/1500:.1f} ha, at 1,000 = {25000/1000:.1f} ha, at 750 (bad yr, 50%) = {25000/750:.1f} ha")
seed={"cereal":(14,110),"peas":(5.4,180),"potato":(1.5,1500)}
for n,(ha,rate) in seed.items():
    kg=ha*rate; print(f" seed {n}: {ha} ha x {rate} = {kg:,.0f} kg; at 80% germ x100/80 = {kg*100/80:,.0f}; +10% resow = {kg*100/80*1.1:,.0f}")
print(f"area listed {14+5.4+1.5} of 28 ha; remainder {28-14-5.4-1.5:.1f} ha")

print("== T5 Winter wood (Part 17.3, 21.3) ==")
share=[("Oct",8),("Nov",14),("Dec",19),("Jan",22),("Feb",17),("Mar",13),("Apr",7)]
print("sum shares",sum(s for _,s in share))
rem=100
print("stack required on the 1st of each month (% of season total):")
for m,s in share:
    print(f" 1 {m}: {rem}%"); rem-=s
print(" Jan-1 rule in Vol10 triggers at <50%, but 59% is needed")
for cords in (2,4,6,12,17.5):
    print(f" {cords} cords: Jan-1 need {cords*.59:.2f}; half {cords*.5:.2f}; shortfall at half {cords*.09:.2f} cords")
print(f"cord = 128 ft3 = {128*0.3048**3:.3f} m3 stacked")
for kg,days in ((10,180),(25,180)): print(f" {kg} kg/d x {days} d = {kg*days} kg")
print(" implied winter-average kg/day per cord of 3 cords over 200 d at 1,100 kg/cord (UNVERIFIED density) =",round(3*1100/200,1))

print("== T6 Spring team-days (Part 34) ==")
def td(ha,p): return ha*(0.4+2.5*p)
d_short_stated=10.8
# workable days
def sundays(a,b):
    n=0; x=a
    while x<=b:
        n+= x.weekday()==6; x+=datetime.timedelta(1)
    return n
for yr in (2026,2027,2028):
    a,b,c=datetime.date(yr,4,25),datetime.date(yr,5,15),datetime.date(yr,5,25)
    sa=sundays(a,b); sc=sundays(a,c)
    print(f" {yr}: short window {(b-a).days+1} d, Sundays {sa}, workable at 60% = {((b-a).days+1-sa)*.6:.1f}; long window {(c-a).days+1} d, Sundays {sc}, workable = {((c-a).days+1-sc)*.6:.1f}; no-Sunday-deduction long = {((c-a).days+1)*.6:.1f}")
long_corr=26*.6
print(f"stated windows 10.8 (used by Vol10 table) and 18.5; corrected long window with Sundays off, 26 d x 0.6 = {long_corr:.1f}")
print("ha  p   team-days  teams@10.8  teams@18.5(stated)  teams@15.6(corrected)")
for ha in (28,11):
    for p in (.3,.5,.7,1.0):
        t=td(ha,p); print(f" {ha:>2} {p:.1f} {t:7.1f} {t/10.8:9.2f} {t/18.5:12.2f} {t/long_corr:14.2f}")
print("Bad spring: 2 teams x 8 days = 16 team-days; area = 16/(0.4+2.5p):")
for p in (.3,.5,.7,1.0): print(f" p={p}: {16/(0.4+2.5*p):.1f} ha")
print("Horse feed: 1.3 ha cut land per horse (Vol10: 2 x 1.3 ha per team); oats 1,200 kg/team = 600 kg/horse; at 1,000 kg/ha = 0.6 ha ->",1.3+0.6,"ha vs 2.4 stated")

print("== T7 Physical values (Part 17.2, 32.3) ==")
g=9.80665
print(f"2.0 kPa = {2000/g:.0f} kg/m2")
for m in (300,400,460,500): print(f" wet sod {m} kg/m2 = {m*g/1000:.2f} kPa; + 2.0 kPa snow = {m*g/1000+2:.2f} kPa")
print(f" snow rake: 200 kg/m2 over 0.6 m = {200/.6:.0f} kg/m3; over 0.4 m = {200/.4:.0f} kg/m3")
def daylen(lat,doy):
    decl=math.radians(23.44)*math.sin(2*math.pi*(284+doy)/365)
    h0=math.radians(-0.833); la=math.radians(lat)
    c=(math.sin(h0)-math.sin(la)*math.sin(decl))/(math.cos(la)*math.cos(decl))
    return 24*math.acos(c)/math.pi
for lat in (51,52,53.5,55):
    for lab,doy in (("21 Dec",355),("21 Jun",172)):
        h=daylen(lat,doy); print(f" lat {lat} {lab}: {int(h)} h {round((h-int(h))*60)} min")
print(" solar tilt: winter = latitude+15 =",52+15,"-",55+15)
print(" ice: stated 15/20/25-30/40 cm; ratios to 15 cm:",[round(x/15,2) for x in (20,27.5,40)])
