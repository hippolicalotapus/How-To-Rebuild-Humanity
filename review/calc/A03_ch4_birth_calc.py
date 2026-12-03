#!/usr/bin/env python3
"""A03 Ch4 supplement: childbirth and newborn arithmetic. Every figure in the chapter comes from here.
Assumptions are labelled ASSUMPTION. Not specialist-reviewed; no physical test."""
import math, datetime as dt

fails = 0
def check(name, got, want, tol=1e-9):
    global fails
    ok = abs(got - want) <= tol
    if not ok: fails += 1
    print(f"CHECK {'ok  ' if ok else 'FAIL'} {name}: got {got:.4f} want {want}")

print("== 1. Due date (Naegele: LMP + 280 days) ==")
for lmp in [dt.date(2026,1,1), dt.date(2026,3,31), dt.date(2026,6,15), dt.date(2026,12,3)]:
    edd = lmp + dt.timedelta(days=280)
    # Naegele calendar form: +7 days, -3 months (+1 year)
    m = lmp.month - 3; y = lmp.year + 1
    if m < 1: m += 12; y -= 1
    try:
        nd = dt.date(y, m, lmp.day) + dt.timedelta(days=7)
    except ValueError:
        nd = None
    print(f"LMP {lmp}  +280 d = {edd}   calendar form = {nd}  diff {(edd-nd).days if nd else 'n/a'} d")
check("280 days = 40 weeks", 280/7, 40)
lmp = dt.date(2026,3,31); edd = lmp + dt.timedelta(days=280)
print("37 wk:", lmp+dt.timedelta(weeks=37), " 41 wk:", lmp+dt.timedelta(weeks=41), " 42 wk:", lmp+dt.timedelta(weeks=42))

print("\n== 2. Blood volume and percent lost (ASSUMPTION: near-term blood volume ~100 mL/kg) ==")
print("mass kg | blood vol mL | 500 mL % | 1000 mL % | 1500 mL %")
for kg in (45, 55, 65, 75):
    bv = 100*kg
    print(f"{kg:7d} | {bv:12d} | {500/bv*100:8.1f} | {1000/bv*100:9.1f} | {1500/bv*100:9.1f}")
check("55 kg, 1000 mL = 18.18 %", 1000/5500*100, 18.1818, 1e-3)

print("\n== 3. Blood-loss estimate from soaked cloth counts (ASSUMPTIONS: mL held per item) ==")
# ranges from original Vol03 s6.1: soaked towel 250-500, soaked heavy pad 50-100; people underestimate by about half
items = {"heavy pad": (50,100), "towel": (250,500)}
def est(pads, towels):
    lo = pads*50 + towels*250; hi = pads*100 + towels*500
    return lo, hi
print("pads towels | counted lo-hi mL | if visual estimates run 50% low: lo-hi mL")
for p,t in [(2,0),(4,0),(6,0),(0,1),(2,1),(4,1),(0,2),(4,2)]:
    lo,hi = est(p,t)
    print(f"{p:4d} {t:6d} | {lo:5d}-{hi:5d}       | {lo:5d}-{hi:5d} (counted) ; guess-only {lo//2}-{hi//2} mean the real figure is {lo}-{hi}")
check("4 pads+1 towel low", est(4,1)[0], 450); check("4 pads+1 towel high", est(4,1)[1], 900)
print("Pour-and-measure: 1 g blood ~ 1 mL (ASSUMPTION). Weigh soaked cloth minus dry cloth: mL ~ g.")
print("Rate of loss: 500 mL in 30 min =", round(500/30,1), "mL/min;  1000 mL in 60 min =", round(1000/60,1))

print("\n== 4. Shock index SI = pulse / systolic BP ==")
print("Rows pulse, columns systolic BP 70..130; flag >=0.9 (watch) >=1.0 (act)")
print("pulse\\SBP " + " ".join(f"{s:5d}" for s in (70,80,90,100,110,120,130)))
for hr in (70,80,90,100,110,120,130,140):
    print(f"{hr:9d} " + " ".join(f"{hr/s:5.2f}" for s in (70,80,90,100,110,120,130)))
check("SI 110/110", 110/110, 1.0); check("SI 90/100", 90/100, 0.9)
print("Pulse with no cuff: the pulse alone >=110 is the original's alarm line; SI needs BP.")
print("Pulse needed for SI 0.9 / 1.0 at SBP 100: ", 0.9*100, 1.0*100, "/min")
print("SBP at which pulse 110 gives SI 1.0:", 110/1.0, " SI 0.9:", round(110/0.9,1))

print("\n== 5. Uterotonic and TXA arithmetic (WHO fixed doses; tablet 200 mcg ASSUMPTION; ampoule 500 mg/5 mL ASSUMPTION) ==")
tab = 200
print("misoprostol prevention 600 mcg =", 600/tab, "tablets;  treatment 800 mcg =", 800/tab, "tablets")
check("600/200", 600/tab, 3); check("800/200", 800/tab, 4)
print("TXA 1 g at 100 mg/mL =", 1000/100, "mL; at 1 mL/min =", 1000/100/1, "min")
print("TXA 500 mg/5 mL ampoules (100 mg/mL): per 1 g dose =", 1000/500, "ampoules; two doses =", 2*1000/500)
print("Dilution NOT needed for 100 mg/mL strength per WHO text read; ampoule strengths vary: read the label.")
print("Second TXA dose earliest at 30 min after first dose start:", "+30 min")

print("\n== 6. Community supply budget (ASSUMPTIONS: crude birth rate 12-20 per 1000/yr; PPH incidence ~6%) ==")
print("pop | births/yr (15/1000) | misoprostol tabs for prevention (3 each) | PPH events expected (6%) | tablets for treatment at 4 | P(>=1 PPH in a year)")
for pop in (100, 300, 1000, 3000):
    b = pop*15/1000
    lam = b*0.06
    print(f"{pop:5d} | {b:6.1f} | {3*b:6.1f} | {lam:5.2f} | {4*lam:5.2f} | {100*(1-math.exp(-lam)):5.1f}%")
b=15; lam=b*.06
print("planning: for 15 births/yr, prevention 45 + treatment for 3 events 12 = 57 tablets/yr; shelf life and storage: see label")
check("1000 pop births", 1000*15/1000, 15)
# probability of at least 3 events with lam 0.9
p_ge3 = 1 - sum(math.exp(-lam)*lam**k/math.factorial(k) for k in range(3))
print(f"Poisson lambda {lam:.2f}: P(>=3 PPH in one year) = {p_ge3*100:.1f}%")
print("Birth kit per birth: 2 cord ties, 1 blade, 6-10 cloths, 30 pads (original s2.5). For 15 births:", 15*2, "ties,", 15, "blades,", 15*6,"-",15*10,"cloths,",15*30,"pads")

print("\n== 7. Newborn: why drying matters (evaporative heat) ==")
# ASSUMPTIONS: latent heat of vaporisation of water ~2,430 kJ/kg near skin temperature; newborn specific heat ~3.5 kJ/kg/K;
# wet film of amniotic fluid on skin 10-50 g (ASSUMPTION, illustrative); all heat from the body (upper bound)
L=2430.0; cp=3.5
for mass in (2.5, 3.5, 4.5):
    print(f"mass {mass} kg:", end=" ")
    for film in (10,20,30,50):
        dT = (film/1000*L)/(mass*cp)
        print(f"film {film} g -> {dT:4.1f} C", end="; ")
    print()
check("3.5 kg, 30 g film", (0.030*L)/(3.5*cp), 5.951, 1e-3)
print("This is an upper bound with no heat from the room or mother. Real cooling is slower; the lesson is direction and size.")

print("\n== 8. Newborn temperature bands (WHO, as quoted in PMC3001630 / PMC6491068) ==")
for lo,hi,name in [(36.5,37.5,"normal"),(36.0,36.4,"mild hypothermia"),(32.0,35.9,"moderate"),(0,31.9,"severe")]:
    print(f"{name}: {lo}-{hi} C")
print("Fahrenheit: 36.5 =", round(36.5*9/5+32,1), " 37.5 =", round(37.5*9/5+32,1), " 36.0 =", round(36*9/5+32,1), " 32.0 =", round(32*9/5+32,1))
print("Axillary note: readings are axillary (armpit); hold 3 min with a mercury-free glass or digital thermometer per its label.")

print("\n== 9. Resuscitation rhythm (arithmetic only) ==")
for rate in (40, 60):
    print(f"ventilation {rate}/min -> one breath every {60/rate:.2f} s")
print("3:1 compressions:breaths at 120 events/min -> compressions", 120*3/4, "breaths", 120/4, "per min; cycle", 4, "events =", 4*0.5, "s")
check("90 compressions/min", 120*3/4, 90); check("30 breaths/min", 120/4, 30)
print("Heart-rate count: 6 s x10 resolution 10/min; 15 s x4 resolution 4/min; 30 s x2 resolution 2/min; threshold <60/min = fewer than 6 beats in 6 s, 15 beats in 15 s.")
check("60/min in 15 s", 60*15/60, 15)

print("\n== 10. Newborn weight, feeding and wet nappies ==")
print("birth kg | 7% loss kg | 10% loss kg (concern line) | regain by day 14")
for bw in (2.5,3.0,3.5,4.0):
    print(f"{bw:7.2f} | {bw*0.93:9.3f} | {bw*0.90:9.3f} | {bw:.2f}")
check("3.5 kg minus 10%", 3.5*0.9, 3.15)
print("Stomach capacity ASSUMPTION (secondary sources, unverified): day 1 ~5-7 mL/feed, day 3 ~22-27, day 10 ~45-60 mL")
print("Feeds: 8-12 per 24 h. At 8 feeds/24 h gap max 3 h; at 12 feeds gap 2 h. Night gap longest allowed 4 h in first week (ASSUMPTION)")
print("Daily milk by day 7 at 150 mL/kg/day (ASSUMPTION common planning figure): 3.5 kg ->", 3.5*150, "mL = ", round(3.5*150/8), "mL per feed at 8 feeds")
check("3.5kg x150", 3.5*150, 525)
print("Expressed-milk cup feeding: 525 mL/day / 8 = 65.6 mL per feed; first day figure 60 mL/kg/day => 3.5kg x 60 =", 3.5*60, "mL/day, /8 =", 3.5*60/8, "mL per feed")
print("Wet nappies per day by day: day1 1, day2 2, day3 3, day4 4, day5+ >=6 (ASSUMPTION common teaching rule)")

print("\n== 11. Labour clock card (log arithmetic) ==")
start = dt.datetime(2026,12,3,6,0)
for label, h in [("first-stage review", 12), ("first-stage 24 h line", 24), ("pushing 2 h", 2), ("pushing 3 h", 3), ("placenta 30 min",0.5), ("placenta 60 min",1), ("6 h watch",6), ("waters broken 18 h",18)]:
    print(f"{label}: start 06:00 -> {(start+dt.timedelta(hours=h)).strftime('%d %b %H:%M')}")
print("Fetal heart rate 110-160/min -> count in 15 s: 28-40 beats (", 110*15/60, "to", 160*15/60, ")")
check("110 per min in 15 s", 110*15/60, 27.5); check("160 per min in 15 s", 160*15/60, 40)
print("Contractions: every 5 min = 2 per 10 min; every 3 min = 3.3 per 10 min; every 2 min = 5 per 10 min")

print("\n== 12. Fundal height ==")
for wk in (20,24,28,32,36):
    print(f"week {wk}: expect about {wk} cm (+/-2): {wk-2}-{wk+2} cm")

print("\n== 13. Pendulum timer ==")
for L in (0.5, 1.0):
    T = 2*math.pi*math.sqrt(L/9.81)
    print(f"L {L} m -> period {T:.3f} s (small swings); swings (back and forth) in 30 s = {30/T:.1f}")
check("1.0 m pendulum period", 2*math.pi*math.sqrt(1.0/9.81), 2.007, 1e-3)
print("A 0.248 m pendulum has period 1.0 s:", round(2*math.pi*math.sqrt(0.248/9.81),3))
print("\nFAILS:", fails)
