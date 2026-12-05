# C10 ch02 and ch08 arithmetic (task T4). Run: python3 ch02_ch08_calc.py
# Assumptions are [UNVERIFIED] planning values, same as ch01_calc.py.
KCAL_DAY, KCAL_KG, LOSS = 2000, 3400, 0.10
def days(edible_kg, people):
    return edible_kg*(1-LOSS)*KCAL_KG/(people*KCAL_DAY)
print("-- ch02 worked example: household of 6, 30 Oct count")
wheat, oats, peas, flour = 480, 120, 90, 40
seed_w, seed_o, seed_p = 70, 0, 45
edible = wheat+oats+peas+flour - seed_w - seed_o - seed_p
print("edible kg", edible, "days at full ration", round(days(edible,6)))
for frac in (1.0, 0.8, 0.6):
    print(f"ration {frac:.0%}: {days(edible,6)/frac:.0f} days")
# harvest 270 days away
need = 270
print("full ration gap days", need-round(days(edible,6)))
print("ration fraction that just reaches day 270:", round(days(edible,6)/need,2))
print("-- ch08 feed budget (animal-days)")
# dry matter per day ~2.5% of body weight (planning), hay is 85% dry matter
def hay_per_day(bw_kg, pct=0.025, dm=0.85): return bw_kg*pct/dm
for name,bw in (("cow 550 kg",550),("sheep 70 kg",70),("goat 50 kg",50),("horse 500 kg",500)):
    print(name, f"{hay_per_day(bw):.1f} kg hay/day, {hay_per_day(bw)*180:.0f} kg per 180-day winter")
hay_kg = 12000
herd = [("cow",550,3),("sheep",70,10),("horse",500,1)]
total = sum(hay_per_day(bw)*n for _,bw,n in herd)
print("herd hay/day", round(total,1), "days of feed", round(hay_kg/total))
winter = 180
short = winter - hay_kg/total
print("short days", round(short))
# keep subset: drop 6 sheep
herd2 = [("cow",550,3),("sheep",70,4),("horse",500,1)]
total2 = sum(hay_per_day(bw)*n for _,bw,n in herd2)
print("after culling 6 sheep: hay/day", round(total2,1), "days", round(hay_kg/total2))
