# C10 ch01 arithmetic check (task W13). Run: python3 ch01_calc.py
# Assumed values are those of development/C10 draft section 9 (all [UNVERIFIED] assumptions).
KCAL_DAY, KCAL_KG, LOSS = 2000, 3400, 0.10
PLANTS, TKW, SURV = 250, 38, 0.8

def seed_rate(germ):
    return PLANTS * TKW / 1000 / (germ * SURV) * 10

g_need = KCAL_DAY * 365 / KCAL_KG / (1 - LOSS)
print(f"grain per person per year: {KCAL_DAY*365/KCAL_KG:.1f} kg eaten, {g_need:.1f} kg in store")
print(f"grain per person per day from store: {g_need/365*1000:.0f} g")
for g in (0.95, 0.90, 0.80, 0.70, 0.60):
    print(f"seed rate at germination {g:.2f}: {seed_rate(g):.1f} kg/ha")
sr = seed_rate(0.90)
print("-- seed share and return ratio")
for y in (3484, 2500, 2000, 1500, 1000, 600):
    print(f"yield {y}: seed share {100*sr/y:.1f} %, return {y/sr:.1f} to 1, ha/person {g_need/(y-sr):.3f}")
print("-- example 1: days of supply, household of 5")
wheat, peas = 700, 150
seed_w, seed_p = 0.5 * sr, 0.5 * 200
edible = wheat - seed_w + peas - seed_p
days = edible * (1 - LOSS) * KCAL_KG / (5 * KCAL_DAY)
print(f"seed wheat {seed_w:.0f} kg, seed peas {seed_p:.0f} kg, edible {edible:.0f} kg, days {days:.0f}")
print(f"gap to a harvest 300 days away: {300-days:.0f} days")
print(f"if the seed were eaten too: {(wheat+peas)*(1-LOSS)*KCAL_KG/(5*KCAL_DAY):.0f} days")
print("-- example 2: sowings in hand")
r70 = seed_rate(0.70)
print(f"rate at 0.70: {r70:.1f}; 90 kg sows {90/r70:.2f} ha; sowings of 1 ha: {90/r70:.2f}")
print("-- example 3: return ratio over three harvests, 66 kg sown on 0.5 ha")
prev = None
for h in (990, 840, 700):
    r = h / 66
    s = f"harvest {h}: yield {h/0.5:.0f} kg/ha, return {r:.1f}"
    if prev: s += f", change {100*(r/prev-1):.0f} %"
    print(s); prev = r
print("-- example 4: least yield that feeds the people on the land they have")
for a in (0.5, 0.3, 0.2, 0.15, 0.1):
    print(f"{a} ha/person: yield must exceed {g_need/a+sr:.0f} kg/ha")
print("-- example 5: feed in animal-days; catch per effort")
print(f"4000 kg hay, 2 cows, 12 kg each per day: {4000/(2*12):.0f} days")
c = (12, 9, 6)
print(f"catch per net-night {c}: fall {100*(1-c[2]/c[0]):.0f} % over two seasons")
print("-- input cliff (draft Table 3 and 10.6)")
print(f"year-1 N-limited wheat 2025 of 3484 = {100*2025/3484:.0f} %")
print(f"frame cut: 290 g/m2 = {290*10} kg/ha")
