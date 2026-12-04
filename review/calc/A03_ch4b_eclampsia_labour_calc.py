#!/usr/bin/env python3
"""A03 Ch4 supplement B: pre-eclampsia/eclampsia (magnesium sulfate arithmetic), labour clock and transfer timing.
Regimens are the commonly published WHO/ACOG-type fixed regimens as seen in search excerpts (2026-12-04),
NOT read in full and NOT specialist-reviewed. ASSUMED marks invented planning inputs. Arithmetic only."""
import math
fails = 0
def check(name, got, want, tol=1e-9):
    global fails
    ok = abs(got-want) <= tol
    if not ok: fails += 1
    print(f"CHECK {'ok  ' if ok else 'FAIL'} {name}: got {got:.4f} want {want}")

print("== 1. Magnesium sulfate heptahydrate 50% = 500 mg/mL ==")
conc = 500.0
check("5 g in mL of 50%", 5000/conc, 10)
check("10 g loading IM in mL of 50%", 10000/conc, 20)
check("4 g IV load mL of 50%", 4000/conc, 8)
# dilute 8 mL of 50% to 20 mL total -> 20%
c_dil = 8*conc/20
check("diluted concentration mg/mL (20%)", c_dil, 200)
check("2 g rescue IV mL of 20%", 2000/c_dil, 10)
print("IV load 20 mL over 5-10 min: rate mL/min", 20/10, "to", 20/5)
print("IV load 20 mL over 10-15 min (slower, our margin): rate mL/min", 20/15, "to", 20/10)
print("Maintenance IM 5 g = 10 mL of 50% every 4 h; lidocaine 2% 1 mL = 20 mg per injection (WHO PQ SmPC excerpt)")
check("lidocaine 1 mL of 2% mg", 20.0*1, 20)

print("\n== 2. Course drug use per woman (IM regimen) ==")
# load: 4 g IV + 10 g IM = 14 g. Maintenance 5 g every 4 h, until 24 h after birth/last fit.
def course_g(hours_load_to_birth, extra_rescue_doses=0):
    # maintenance doses at 4,8,... up to birth, then 24 h more (doses continue every 4 h)
    total_h = hours_load_to_birth + 24
    n_maint = int(total_h // 4)
    g = 14 + 5*n_maint + 2*extra_rescue_doses
    return n_maint, g
print("hours load->birth | maintenance doses | total g | 10-mL (5 g) ampoules | mL of 50%")
for h in (0, 4, 8, 12, 24):
    n,g = course_g(h)
    print(f"{h:3d} | {n:2d} | {g:5.0f} | {g/5:5.1f} | {g/0.5:6.0f}")
n,g = course_g(12, extra_rescue_doses=1)
print("12 h to birth with one 2 g rescue:", n, "maint doses,", g, "g")
check("12 h to birth total g (no rescue)", course_g(12)[1], 14+5*9)
check("12 h to birth, ampoule count (5 g ampoules, rounded up)", math.ceil(course_g(12)[1]/5), 12)
print("Plan per woman: ceil(g/5) ampoules + 2 spare (rescue 2 g IV needs 4 mL of 50%; one 5 g ampoule covers 2 rescues) + waste")
planning_amp = 12 + 2
print("Planning ampoules per woman (5 g/10 mL):", planning_amp)

print("\n== 3. Monitoring thresholds before every IM maintenance dose ==")
print("RR >= 16/min -> in 30 s count >=", 16/2)
print("Urine >= 30 mL/h (ACOG type) -> per 4 h:", 30*4, "; WHO-type >=100 mL per 4 h = ", 100/4, "mL/h")
print("Patellar reflex present. If any fails: withhold dose, recheck in 30 min.")

print("\n== 4. Toxicity ladder (recalled textbook levels, mmol/L; UNVERIFIED) ==")
mg_mw = 24.305
def mgdl_from_meq(meq): return meq/2*mg_mw/10  # mEq/L -> mmol/L (/2) -> mg/dL
for label,meq in (("therapeutic low",4),("therapeutic high",7),("reflex loss ~",10),("respiratory depression ~",12),("cardiac arrest ~",30)):
    print(f"{label:28s} {meq:3d} mEq/L = {meq/2:5.1f} mmol/L = {mgdl_from_meq(meq):5.1f} mg/dL")
check("4 mEq/L as mg/dL", mgdl_from_meq(4), 4.861, 1e-2)
check("7 mEq/L as mg/dL", mgdl_from_meq(7), 8.507, 1e-2)
print("Antidote: calcium gluconate 10% 10 mL (1 g) IV over 10 min => 1 mL/min")
check("calcium gluconate 10% mL for 1 g", 1000/100, 10)

print("\n== 5. Why urine output matters: one-compartment accumulation model (ILLUSTRATIVE; t1/2 ASSUMED) ==")
tau = 4.0
for t_half,label in ((4,"normal kidneys (ASSUMED t1/2 4 h)"),(8,"reduced (ASSUMED 8 h)"),(12,"poor (ASSUMED 12 h)"),(24,"oliguria (ASSUMED 24 h)")):
    k = math.log(2)/t_half
    R = 1/(1-math.exp(-k*tau))
    print(f"{label:38s} k={k:.4f}/h accumulation factor R={R:.2f}  (relative to single dose peak)")
R4 = 1/(1-math.exp(-math.log(2)/4*tau)); R12 = 1/(1-math.exp(-math.log(2)/12*tau))
check("R at t1/2=tau is 2", R4, 2.0, 1e-9)
print("Ratio poor/normal kidneys:", R12/R4)

print("\n== 6. Blood pressure arithmetic ==")
def MAP(s,d): return (s+2*d)/3
for s,d in ((140,90),(160,110),(180,120),(110,70)):
    print(f"{s}/{d}: MAP {MAP(s,d):.1f}")
check("MAP 160/110", MAP(160,110), 126.6667, 1e-3)
print("Antihypertensive (nifedipine immediate-release 10 mg capsule/tablet, WHO/ACOG-type): recheck BP every 20-30 min;")
print("author-set conservative cap: stop and reassess after 3 doses = 30 mg (our cap, NOT a published limit).")
for n in (1,2,3): print("doses",n,"cumulative mg",10*n)

print("\n== 7. Prevention budget (per woman) ==")
asp_days = (36-12)*7
print("Low-dose aspirin 12->36 wk days:", asp_days, "tablets of 75 mg (or 81 mg) =", asp_days)
check("aspirin tablets 12-36 wk", asp_days, 168)
asp_to_term = (37-12)*7
print("12->37 wk:", asp_to_term)
# calcium: 1.5 g elemental, carbonate 40% elemental
ca_el = 1.5; carb_g = ca_el/0.40
weeks = 20  # 20 wk to 40 wk ASSUMED
print("Calcium carbonate (40% elemental) for 1.5 g elemental/day:", carb_g, "g/day;", weeks, "weeks =", carb_g*7*weeks, "g")
check("carbonate g/day", carb_g, 3.75)
check("500 mg carbonate tablets/day (200 mg elemental each)", carb_g/0.5, 7.5)
print("Calcium by milk at ~120 mg/100 mL (ASSUMED): litres/day for 1.5 g:", 1500/120*0.1)
check("tablets 500 mg carbonate for 20 weeks at 7.5/day", 7.5*140, 1050)
print("tablets/yr if 4.5 births each at 1050:", 4.5*1050)
print("Calcium by milk 2 g:", 2000/120*0.1)
print("Elemental per 500 mg carbonate tablet:", 500*0.4, "mg ; 1.5 g needs", 1500/200, "tablets")

print("\n== 8. Community Mg/antihypertensive stock (ASSUMED inputs) ==")
print("Pop | births/yr (15/1000 ASSUMED) | severe PE/eclampsia 0.5% of births (ASSUMED) | 1-yr cases | ampoules (5 g) at 14 per case")
for pop in (100,300,1000,5000):
    b = pop*15/1000
    cases = b*0.005
    print(f"{pop:5d} | {b:5.1f} | {cases:5.2f} | {math.ceil(cases):2d} | {math.ceil(cases)*planning_amp}")
print("Small groups: expected cases are <1 per year; one full course per 300 people is the planning unit. Shelf life matters more than count.")
print("Probability of at least one case in a year given expected m cases (Poisson):")
for m in (0.1,0.25,0.5,1,2):
    print(f"m={m}: {1-math.exp(-m):.3f}")
m300 = 300*15/1000*0.005
check("expected cases per year, 300 people", m300, 0.0225)
print("P(at least one case in a year), pop 100/300/1000/5000:", [round(1-math.exp(-pop*15/1000*0.005),4) for pop in (100,300,1000,5000)])
print("Years of stock needed for a 95% chance of one case, 300 people:", round(math.log(0.05)/-m300,1))

print("\n== 9. Labour clock (partograph arithmetic; WHO 2020 notes active phase from 5 cm, older chart 4 cm; here 4 cm like original lineage) ==")
print("Alert line: 1 cm/h from 4 cm. Action line 4 h to the right of the alert line.")
print("Hours after first plotting at 4 cm | alert-line dilation (cm) | action-line dilation (cm)")
for h in range(0,13):
    a = min(10,4+h)
    act = min(10,4+max(0,h-4))
    print(f"{h:2d} | {a:4.1f} | {act:4.1f}")
check("hours to 10 cm on alert line", 10-4, 6)
check("hours to 10 cm on action line", 10-4+4, 10)
print("Second stage limits from the Original: first baby 3 h, later babies 2 h; first stage 24 h no change.")
print("Contraction clock: 3 or more in 10 min each lasting 40+ s is adequate (recalled, UNVERIFIED).")
print("Fetal heart 110-160/min: beats in 15 s:", 110/4, "to", 160/4, "; in 30 s:", 110/2, "to", 160/2, "; in 60 s: 110-160")
print("Below 110 or above 160 between contractions at two checks = alarm.")

print("\n== 10. Transfer timing ==")
print("Latest departure after the alert line crossing is the time left to the action line minus travel time. Alert line crossed at t_a; action line reached at t_a+4 h.")
print("distance km | foot-litter 3 km/h h | cart 5 km/h h | horse/bike 10 km/h h | road vehicle 30 km/h h")
for d in (5,10,20,40,80):
    print(f"{d:3d} | {d/3:5.1f} | {d/5:5.1f} | {d/10:5.1f} | {d/30:5.1f}")
print("Decision: if travel time T >= 4 h, leave when she is 'at or near the alert line' (before the action line), or earlier. If T < 4 h, may wait to the action line but pack and arrange transport at the alert line.")
print("Litter walk (3 km/h ASSUMED): 20 km takes", round(20/3,1), "h; 4 bearers at a time, relief every 1 km (ASSUMED) -> a team of 8 shares the load")
print("Water for the walk (ASSUMED 500 mL/h for the mother): for 6.7 h =", round(500*20/3), "mL")
print("\nTOTAL FAILS:", fails)
