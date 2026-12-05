"""C07 ch 8: feed budget arithmetic. Standard library only.
ASSUMED, not sourced: dry-matter intake 2.5 % of live weight per day for cattle and horses, 3.0 % sheep and goats,
maintenance only; hay 85 % dry matter; 15 % waste when fed on the ground; shrinkage 10 % in storage.
All herds below are invented to show the method."""
DM = 0.85
def hay_need(n, kg, intake, days, waste=0.15, shrink=0.10):
    dm = n*kg*intake*days
    hay = dm/DM
    return hay, hay/(1-waste)/(1-shrink)
print("== 1. winter feed for an invented herd (kg hay as fed, then with waste and storage loss)")
herd = {"cow 500 kg":(3,500,0.025),"ewe 60 kg":(12,60,0.03),"goat 50 kg":(4,50,0.03)}
for winter in (180,210,240,270):
    tot=0; tot2=0
    for k,(n,kg,i) in herd.items():
        a,b=hay_need(n,kg,i,winter); tot+=a; tot2+=b
    print("winter %d d: %.0f kg as fed, %.0f kg to cut and store" % (winter,tot,tot2))
print("== 2. how many animals the hay supports: stored hay 9000 kg to cut; 240 d winter")
store=9000
for label,(kg,i) in {"cow 500 kg":(500,0.025),"ewe 60 kg":(60,0.03)}.items():
    per = kg*i*240/DM/(1-0.15)/(1-0.10)
    print("%s: %.0f kg per head per winter; supports %.1f head" % (label,per,store/per))
print("== 3. cut the herd in autumn: hay short by x %, animals to sell or slaughter (equal sizes)")
for short in (10,20,30,40,50):
    n=12
    print("short %d %%: keep %d of %d ewes" % (short, round(n*(1-short/100)), n))
print("== 4. meat kept by cold: frozen carcass 100 kg held below 0 C; days to thaw-risk is not computed (no data)")
print("== 5. ice thickness rule is NOT given here; see B01 ch 8 and A01 ch 8.")
