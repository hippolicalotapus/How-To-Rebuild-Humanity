"""C12 Ch1 calculations: inflation rates, holding loss, ration/days-of-supply, mutual-credit ledger invariant, panic-buying multiplier.
Run: python3 -I review/calc/C12_ledger_calc.py   (output saved to C12_ledger_calc.out.txt)
Hand-derived values are asserted so a wrong formula fails loudly."""
from math import log, exp
D=30  # days per month convention [A]
def daily(m): return (1+m)**(1/D)-1          # m monthly rate as fraction
def monthly(d): return (1+d)**D-1
def doubling(d): return log(2)/log(1+d)      # days
print("== 1. Rate conversions (30-day month) ==")
print(f"50%/month  -> daily {daily(.5)*100:.3f}%  doubling {doubling(daily(.5)):.1f} d")
assert abs(doubling(daily(.5))-D*log(2)/log(1.5))<1e-9 and abs(doubling(daily(.5))-51.29)<0.01
print(f"322%/month -> daily {daily(3.22)*100:.2f}%  doubling {doubling(daily(3.22)):.1f} d")
assert abs(doubling(daily(3.22))-14.44)<0.01
print(f"41%/day    -> monthly {monthly(.41)*100:,.0f}%  doubling {doubling(.41):.2f} d")
assert abs(doubling(.41)-2.0173)<0.001   # hand: 0.693147/0.343590
print(f"19%/day    -> monthly {monthly(.19)*100:,.0f}%  doubling {doubling(.19):.2f} d  (source: >19,000%/month; check 18,400% shown here)")
assert abs(monthly(.19)-183.6)<0.5   # hand: 30*ln1.19=5.2186, e^5.2186=184.6 -> 1.19^30-1=183.6 (18,360%)

print("   NOTE: 41%/day (Oct 1923 peak) and 322%/month (Aug 1922-Nov 1923 average) are different periods; do not convert one into the other.")

print("\n== 2. Value of 1 unit of cash held t days at daily inflation d: 1/(1+d)^t ==")
rates=[0.01,0.05,0.19,0.41]; days=[1,3,7,14]
print("d/day  "+"  ".join(f"t={t:>2}" for t in days))
for d in rates:
    row=[1/(1+d)**t for t in days]
    print(f"{d*100:4.0f}%  "+"  ".join(f"{v:5.3f}" for v in row))
assert abs(1/(1.05)**7-0.7107)<0.0005 and abs(1/(1.41)**3-0.3567)<0.0005
# weekly wage: average age of money if spent evenly over 7 days, paid at day 0
d=0.05
avg=sum(1/(1+d)**t for t in range(7))/7
print(f"Weekly wage at 5%/day spent evenly (1/7 per day, days 0..6): real value kept {avg:.3f} of face; spent all on day 0: 1.000")
assert abs(avg-0.8680)<0.0005  # hand: (1-1.05^-7)/(1-1/1.05)/7 = 0.28932/0.047619/7

print("\n== 3. Food stock, days of supply, ration fraction ==")
N=100; e=2100; c=3400   # kcal/person/day [S Sphere]; kcal/kg grain-equivalent [A]
stock=12000             # kg grain-equivalent [illustrative]
need_day=N*e/c          # kg/day
days_sup=stock/need_day
print(f"need {need_day:.2f} kg/day; stock {stock} kg lasts {days_sup:.1f} d")
assert abs(need_day-61.7647)<0.001 and abs(days_sup-194.29)<0.01
H=300
f=stock/(need_day*H)
print(f"Next harvest in {H} d -> ration fraction {f:.3f} ({f*e:.0f} kcal/person/day average)")
assert abs(f-0.6476)<0.0005
# age-weighted shares: weights ASSUMED relative needs, not sourced
groups={"0-4":(12,0.5),"5-14":(20,0.85),"15-59":(55,1.0),"60+":(13,0.85)}
sw=sum(n*w for n,w in groups.values()); print(f"sum n*w = {sw:.2f} (N={sum(n for n,_ in groups.values())})")
kg_day_avail=stock/H
print(f"Available {kg_day_avail:.2f} kg/day")
for g,(n,w) in groups.items():
    per=kg_day_avail*w/sw
    print(f"  {g:>5}: n={n:>2} w={w:.2f} ration {per*1000:6.1f} g/person/day  group total {per*n:6.2f} kg/day")
tot=sum(kg_day_avail*w/sw*n for n,w in groups.values()); assert abs(tot-kg_day_avail)<1e-9
assert abs(sw-(6+17+55+11.05))<1e-9

print("\n== 4. Mutual-credit ledger invariant ==")
bal={h:0 for h in "ABCDEF"}
tx=[("A","B",40),("B","C",25),("C","A",10),("D","A",30),("E","D",15),("F","C",50),("A","F",20),("B","E",35),("C","D",12),("D","F",8),("E","B",5),("F","A",18)]
limit=-60
for payer,payee,amt in tx:
    if bal[payer]-amt<limit: print("  REFUSED (limit)",payer,payee,amt); continue
    bal[payer]-=amt; bal[payee]+=amt
print("  balances:",bal,"sum =",sum(bal.values()))
assert sum(bal.values())==0
assert bal=={"A":-2,"B":-15,"C":53,"D":-11,"E":15,"F":-40}  # hand-summed
print("  min balance",min(bal.values()),"limit",limit)

print("\n== 5. Panic-buying multiplier ==")
for h,k in [(0.1,7),(0.3,7),(0.5,14)]:
    m=1+h*k
    print(f"  hoarding share h={h}, extra days k={k}: demand x{m:.1f}; a 14-day shelf stock lasts {14/m:.1f} d")
assert abs(14/(1+0.3*7)-4.516)<0.001
print("\n== 6. Basket price index (fixed quantities) ==")
basket=[("grain kg",10,2.00,2.60),("salt kg",0.5,8.0,10.0),("lamp oil L",2,5.0,7.5),("firewood load",1,20.0,25.0)]
c0=sum(q*a for _,q,a,b in basket); c1=sum(q*b for _,q,a,b in basket)
r=c1/c0; dd=r**(1/7)-1
print(f"cost0 {c0:.2f} cost1 {c1:.2f} ratio {r:.4f} -> weekly {100*(r-1):.1f}%, daily {100*dd:.2f}%, 30-day {100*(r**(30/7)-1):.0f}%, doubling {doubling(dd):.1f} d")
assert c0==54.0 and c1==71.0 and abs(r-1.31481)<1e-4 and abs(dd-0.03984)<2e-4
print("\n== 7. Ledger exposure ==")
pos=sum(v for v in bal.values() if v>0); neg=-sum(v for v in bal.values() if v<0)
print(f"sum of credits {pos}, sum of debts {neg}"); assert pos==neg==68
print("\nALL ASSERTIONS PASSED")
