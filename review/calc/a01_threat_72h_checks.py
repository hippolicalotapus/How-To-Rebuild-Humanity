"""A01 Vol01 Ch1 threat assessment and the 72-hour plan: calculations.
Run: python3 review/calc/a01_threat_72h_checks.py   (exit 1 if any check fails)

SOURCE STATUS (read 2026-12-03 as search excerpts only, not full documents):
 - fallout decay R(t)=R1*t^-1.2 and the 7-10 rule: HHS REMM nuclear-detonation guidance, DHS quick reference guide,
   OSHA radiation page (excerpts).  Source-supported (excerpt level).
 - wind chill formula, imperial form: US National Weather Service brochure (excerpt).  Metric form (Environment
   Canada) is checked here against it by unit conversion; the Canadian text itself was NOT read.
 - Health Canada: risk of frostbite and windburn increases below wind chill -27 (excerpt).
 - safety-zone separation distance = 4 x flame height: Butler and Cohen 1998 via a 2014 review (excerpt).
ASSUMED / REMEMBERED, UNVERIFIED: shielding half-value thicknesses (mass-thickness rule ~14 g/cm2), frostbite time
 bands 10-30 / 5-10 / 2-5 min, walking energy 0.7 kcal/kg/km, snow multipliers, sound speed formula (standard physics,
 but not re-read), dry wood 15 MJ/kg, open-fire efficiency, idle fuel flow, food energy densities, rule-of-threes
 intervals, freezer 48 h / 24 h, 30-30 lightning rule, fire spread speeds, go/stay margin of 2."""
import math, sys
fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g} want {w:.5g} +/-{t}")
    fails += (not ok)

# ---------------------------------------------------------------- T1 hazard priority score
print("== T1 hazard ranking: imminence band 1-5 (5 = harm within 1 h), severity 1-5, spread 1-3 ==")
# imminence bands: 5 = harm within 1 h, 4 = within 6 h, 3 = within 24 h, 2 = within 3 days, 1 = longer
def imminence(h):
    for lim, s in ((1, 5), (6, 4), (24, 3), (72, 2)):
        if h <= lim: return s
    return 1
haz = [  # name, severity, hours to harm, spread (1 me, 2 household, 3 many)
    ("Gas smell in house", 5, 0.2, 3),
    ("House fire, spreading", 5, 0.1, 3),
    ("-30 C night, no heat", 5, 6, 3),
    ("Bleeding casualty", 5, 0.1, 1),
    ("Carbon monoxide from improvised heater", 5, 1, 3),
    ("Contaminated tap water", 3, 72, 3),
    ("Food running out (5 days stock)", 4, 120, 3),
    ("Strangers approaching", 3, 3, 2),
]
prod = sorted(((sv * imminence(h) * sp, n) for n, sv, h, sp in haz), reverse=True)
print("PRODUCT rule (severity x imminence x spread) - shown to expose its flaw:")
for i, (sc, n) in enumerate(prod, 1): print(f"  {i}. {sc:3d}  {n}")
d = dict((n, sc) for sc, n in prod)
chk("product rule scores a bleeding casualty only 1 point above 'strangers approaching' (flaw)", d["Bleeding casualty"] - d["Strangers approaching"], 1, 0)
chk("product rule ranks bleeding casualty below the cold night (flaw)", float(d["Bleeding casualty"] < d["-30 C night, no heat"]), 1.0, 0)
lex = sorted(((imminence(h), sv, sp, n, h) for n, sv, h, sp in haz), reverse=True)
print("ADOPTED rule: sort by imminence band, then severity, then spread (lexicographic):")
for i, (im, sv, sp, n, h) in enumerate(lex, 1): print(f"  {i}. band {im} sev {sv} spread {sp}  {n} (harm within ~{h} h)")
chk("top four are the band-5 hazards", float(all(r[0] == 5 for r in lex[:4])), 1.0, 0)
chk("bleeding casualty is in the top four", float("Bleeding casualty" in [r[3] for r in lex[:4]]), 1.0, 0)

# ---------------------------------------------------------------- T2 fallout decay
print("\n== T2 fallout dose-rate decay R(t)=R1*t^-1.2 (t hours after detonation) and the 7-10 rule ==")
def R(t): return t ** -1.2
chk("R(7)/R(1) is about 0.1", R(7), 0.1, 0.005)
chk("R(49)/R(1) is about 0.01", R(49), 0.01, 0.0007)
chk("R(343)/R(1) is about 0.001", R(343), 0.001, 0.0001)
print("t_h | fraction of 1-hour rate | percent")
for t in (0.5, 1, 2, 3, 4, 6, 7, 12, 24, 48, 49, 72, 168, 343):
    print(f"{t:6.1f} | {R(t):.5f} | {100*R(t):7.3f} %")
print("Doses indoors: accumulated dose D(t1,t2) = 5*R1*(t1^-0.2 - t2^-0.2)  (exponent -1.2 integrated)")
def D(t1, t2): return 5 * (t1 ** -0.2 - t2 ** -0.2)   # in units of R1 * hour
print("window | dose in units of (1-hour rate x 1 h) | share of dose from 1 h to 2 weeks")
total = D(1, 336)
for t1, t2 in ((1, 24), (24, 48), (48, 72), (72, 336), (4, 24), (24, 336), (1, 4)):
    print(f"{t1:4d}-{t2:<4d} h | {D(t1,t2):6.3f} | {100*D(t1,t2)/total:5.1f} %")
chk("dose 1-336 h in R1*h units", total, 5 * (1 - 336 ** -0.2), 1e-9)
# numerical check of the integral
num = sum(((i + 0.5) * 0.01 + 1) ** -1.2 * 0.01 for i in range(int((336 - 1) / 0.01)))
chk("numeric integral equals closed form", num, total, 0.002)
def t_for_fraction(f): return f ** (-1 / 1.2)
print("time after burst at which the outdoor rate has fallen to a fraction f of the 1-hour value:")
for f in (0.5, 0.1, 0.01, 0.001):
    print(f"  f={f}: t = {t_for_fraction(f):8.2f} h = {t_for_fraction(f)/24:6.2f} days")
chk("t for f=0.1", t_for_fraction(0.1), 6.8, 0.1)
chk("t for f=0.01", t_for_fraction(0.01), 46.4, 0.5)
print("Worked example: a meter outside reads 20 units/h at t=10 h. Scale to 1 h: R1 = 20*10^1.2 =", round(20 * 10 ** 1.2, 1))
chk("R1 from reading", 20 * 10 ** 1.2, 316.9, 0.1)
print("  then at t=48 h expect", round(316.9 * R(48), 2), "units/h, at t=96 h", round(316.9 * R(96), 2))
print("\nShielding by mass thickness (UNVERIFIED rule): half-value layer ~14 g/cm2 = 140 kg/m2; PF = 2^(x/HVL)")
HVL_G = 14.0
mats = {"concrete 2.3": 2.3, "brick 1.8": 1.8, "packed earth 1.6": 1.6, "water 1.0": 1.0, "dry wood 0.5": 0.5, "snow 0.1": 0.1}
print("material (g/cm3) | HVL cm | thickness cm for PF 10 | PF at 10 cm | PF at 30 cm | PF at 100 cm")
for m, rho in mats.items():
    hvl = HVL_G / rho
    tpf10 = hvl * math.log2(10)
    print(f"{m:18s} | {hvl:6.1f} | {tpf10:7.1f} | {2**(10/hvl):8.2f} | {2**(30/hvl):9.1f} | {2**(100/hvl):10.0f}")
chk("HVL concrete cm", HVL_G / 2.3, 6.09, 0.01)
chk("PF 10 needs 3.32 HVL", math.log2(10), 3.3219, 1e-3)
print("Cap: do not credit any protection factor above 100 in planning (corner geometry, skyshine, openings).")

# ---------------------------------------------------------------- T3 wind chill
print("\n== T3 wind chill (metric, Environment Canada form) checked against the US imperial form ==")
def wc_metric(Ta, Vkmh):
    v = Vkmh ** 0.16
    return 13.12 + 0.6215 * Ta - 11.37 * v + 0.3965 * Ta * v
def wc_imperial_to_C(Ta, Vkmh):
    Tf = Ta * 9 / 5 + 32; mph = Vkmh / 1.609344; v = mph ** 0.16
    wf = 35.74 + 0.6215 * Tf - 35.75 * v + 0.4275 * Tf * v
    return (wf - 32) * 5 / 9
worst = 0
for Ta in (-5, -10, -20, -30, -40):
    for V in (10, 20, 30, 50, 70):
        worst = max(worst, abs(wc_metric(Ta, V) - wc_imperial_to_C(Ta, V)))
chk("max difference metric vs imperial formula (deg C)", worst, 0, 0.1)
print("Ta C | V 10 | 20 | 30 | 50 | 70 km/h (wind chill, deg C)")
for Ta in (-5, -10, -15, -20, -25, -30, -35, -40):
    print(f"{Ta:4d} | " + " | ".join(f"{wc_metric(Ta, V):6.1f}" for V in (10, 20, 30, 50, 70)))
# hand calc: 30**0.16 = 1.7230; 13.12 - 12.431 - 19.591 - 13.662 = -32.56
chk("-20 C at 30 km/h (hand-calculated)", wc_metric(-20, 30), -32.56, 0.02)
print("Air temperature at which the wind chill reaches -27 and -40 for given wind (bisection):")
def Ta_for(target, V):
    lo, hi = -80, 10
    for _ in range(60):
        mid = (lo + hi) / 2
        if wc_metric(mid, V) > target: hi = mid
        else: lo = mid
    return (lo + hi) / 2
for V in (10, 20, 30, 50):
    print(f"  V={V:2d} km/h: wind chill -27 at {Ta_for(-27,V):6.1f} C ; -40 at {Ta_for(-40,V):6.1f} C")
chk("check root", wc_metric(Ta_for(-27, 20), 20), -27, 1e-6)

# ---------------------------------------------------------------- T4 flash-to-bang
print("\n== T4 flash-to-bang distance d = c*t, c = 331.3 + 0.606*T (m/s, T in C) ==")
def c_air(T): return 331.3 + 0.606 * T
for T in (20, 0, -20, -35):
    print(f"T={T:4d} C: c={c_air(T):6.1f} m/s; distance per second {c_air(T):5.0f} m; seconds per km {1000/c_air(T):4.2f}")
chk("c at 20 C", c_air(20), 343.4, 0.1)
chk("c at -20 C", c_air(-20), 319.2, 0.1)
print("Rule: km = seconds / 3 (error at -20 C:", round(100 * (1 / 3 - 1 / (1000 / c_air(-20))) / (1 / 3), 1), "% in distance units)")
print("30-30 rule (UNVERIFIED teaching rule): shelter if flash-to-bang < 30 s (about", round(30 * c_air(20) / 1000, 1), "km at 20 C); stay in 30 min after last thunder")

# ---------------------------------------------------------------- T5 daylight
print("\n== T5 day length, latitude 53.5 N (central Alberta), horizon correction -0.833 deg ==")
def day_hours(lat, N):
    dec = math.radians(23.44) * math.cos(2 * math.pi * (N - 172) / 365)
    dec = math.asin(math.sin(dec))
    phi = math.radians(lat)
    x = (math.sin(math.radians(-0.833)) - math.sin(phi) * math.sin(dec)) / (math.cos(phi) * math.cos(dec))
    x = max(-1, min(1, x))
    return 2 * math.degrees(math.acos(x)) / 15
import datetime
def doy(m, d): return datetime.date(2026, m, d).timetuple().tm_yday
print("date | hours of daylight | dark hours")
for lbl, (m, d) in {"1 Oct": (10, 1), "1 Nov": (11, 1), "1 Dec": (12, 1), "21 Dec": (12, 21), "15 Jan": (1, 15), "15 Feb": (2, 15), "21 Jun": (6, 21)}.items():
    h = day_hours(53.5, doy(m, d)); print(f"{lbl:6s} | {h:5.2f} h ({int(h)} h {round((h-int(h))*60):02d} min) | {24-h:5.2f}")
# hand calc Dec 21: cos H = (sin(-0.833)-sin53.5*sin(-23.44))/(cos53.5*cos23.44)=0.5594, H=55.99 deg -> 7.47 h
chk("Dec 21 daylight lat 53.5 (hand-calculated)", day_hours(53.5, doy(12, 21)), 7.47, 0.02)
chk("equinox day length slightly over 12 h (refraction)", day_hours(53.5, doy(3, 20)), 12.2, 0.15)
chk("original says 7-8 h in December: Dec 1 and Dec 21 both inside", float(7 <= day_hours(53.5, doy(12, 21)) <= 8 and 7 <= day_hours(53.5, doy(12, 1)) <= 8), 1.0, 0)
DEC = day_hours(53.5, doy(12, 21))

# ---------------------------------------------------------------- T6 travel budget
print("\n== T6 stay-or-go: daylight distance and energy ==")
def daylight_range(day_h, speed_kmh, camp_h=1.5): return max(0, day_h - camp_h) * speed_kmh
print("terrain | speed km/h | usable km in a 7.47 h day (21 Dec) (1.5 h kept for shelter and fire)")
terr = {"cleared road, packed snow": 4.5, "road, loose 15 cm snow": 3.0, "field, 30 cm snow, no snowshoes": 1.8, "bush, 40 cm snow": 1.2, "snowshoes in 30 cm powder": 2.5}
for k, v in terr.items(): print(f"{k:32s} | {v:4.1f} | {daylight_range(DEC, v):5.1f}")
chk("range packed snow", daylight_range(7.47, 4.5), 26.9, 0.1)
def walk_kcal(body, load, km, snow_mult, kcal_kg_km=0.7): return (body + load) * kcal_kg_km * snow_mult * km
print("energy = (body+load) kg x 0.7 kcal/kg/km x snow multiplier x km (UNVERIFIED coefficients)")
for km, mult in ((5, 1.0), (10, 1.5), (15, 1.8), (20, 2.5)):
    print(f"75 kg + 10 kg load, {km:2d} km, multiplier {mult}: {walk_kcal(75,10,km,mult):6.0f} kcal")
chk("15 km at 1.8", walk_kcal(75, 10, 15, 1.8), 1606.5, 0.1)
need_h = 20 / 3.0
print(f"Example 20 km at 3 km/h: {need_h:.1f} h walking + 1.5 h camp = {need_h+1.5:.1f} h versus {DEC:.1f} h of daylight -> {'fits' if need_h+1.5 <= DEC else 'does not fit: needs an overnight, so do not go unless shelter-building kit is carried'}")
chk("20 km does not fit", float(need_h + 1.5 > DEC), 1.0, 0)

# ---------------------------------------------------------------- T7 days of supply and melt energy
print("\n== T7 days-of-supply and snow-melting energy ==")
def days(stock, n, per_person_day): return stock / (n * per_person_day)
print("water: 4 people, 3 L/day each, 180 L in the hot-water tank + 40 L stored:", round(days(220, 4, 3), 1), "days; at 2 L/day:", round(days(220, 4, 2), 1))
chk("days water at 3 L", days(220, 4, 3), 18.33, 0.01)
print("food: 60,000 kcal for 4 at 2,500 kcal/day:", round(days(60000, 4, 2500), 1), "days; at 2,000:", round(days(60000, 4, 2000), 1), "; at 3,500 (hard cold work):", round(days(60000, 4, 3500), 1))
chk("days food at 2500", days(60000, 4, 2500), 6.0, 1e-9)
c_ice, L_f, c_w = 2.09, 334.0, 4.186   # kJ/kg/K, kJ/kg, kJ/kg/K
def melt_kj(T_snow, T_final): return -T_snow * c_ice + L_f + c_w * T_final
print("energy to turn 1 kg of snow at -20 C into water at 20 C:", round(melt_kj(-20, 20), 1), "kJ; to boiling (100 C):", round(melt_kj(-20, 100), 1), "kJ")
chk("melt to 20 C", melt_kj(-20, 20), 459.5, 0.5)
chk("melt to 100 C", melt_kj(-20, 100), 794.4, 0.5)
WOOD_MJ = 15.0
for eta in (0.10, 0.15, 0.30):
    kg_wood_per_L = melt_kj(-20, 100) / 1000 / (WOOD_MJ * eta)
    print(f"  wood needed per litre of boiled water from -20 C snow, system efficiency {eta:.2f}: {kg_wood_per_L:.2f} kg; 12 L/day -> {12*kg_wood_per_L:.1f} kg wood/day")
chk("wood per litre at eta 0.15", melt_kj(-20, 100) / 1000 / (WOOD_MJ * 0.15), 0.353, 0.002)
print("snow volume per litre of water at 10:1 =", 10, "L of loose snow; 12 L/day needs", 120, "L of loose snow (about 12 buckets of 10 L)")

# ---------------------------------------------------------------- T8 watch roster
print("\n== T8 night watch: dark hours", round(24 - DEC, 1), "; watch length w; n people on the rota ==")
dark = 24 - DEC
print("n | watches per night (w=2) | watches each | longest unbroken sleep h (=(n-1)*w) | meets 4 h block?")
for n in range(2, 9):
    w = 2.0
    wn = math.ceil(dark / w)
    each = wn / n
    block = (n - 1) * w
    print(f"{n} | {wn} | {each:4.1f} | {block:4.1f} | {'yes' if block >= 4 else 'NO'}")
chk("n=3 longest sleep block", (3 - 1) * 2.0, 4.0, 0)
print("Bed-time watch fraction awake per person per night, n=4, w=2: ", round(100 * (math.ceil(dark / 2) / 4 * 2) / dark, 1), "% of the dark period awake on watch")

# ---------------------------------------------------------------- T9 grab bag
print("\n== T9 grab bag mass vs 10-15 % of body weight ==")
bag = [("warm layers spare + hat + mitts", 1.8), ("sleeping bag (winter, synthetic)", 2.0), ("tarp 3x4 m + 15 m cord", 1.2), ("water bottle 1.5 L full", 1.7),
       ("metal pot 1 L + cup", 0.45), ("water treatment (bleach 100 mL, filter cloth)", 0.2), ("fire kit", 0.25), ("knife + folding saw", 0.6),
       ("first aid kit + medicines", 0.7), ("headlamp + spare cells", 0.25), ("whistle, mirror, map, compass, pen", 0.3), ("hygiene + trowel", 0.4), ("papers, cash", 0.1)]
food_kcal = 3 * 2500
mix = {"nuts": (6.0, 0.3), "hard cheese": (4.0, 0.2), "oats (dry)": (3.8, 0.2), "dried fruit": (3.2, 0.1), "chocolate": (5.3, 0.1), "jerky": (3.5, 0.1)}
mean_density = sum(d * f for d, f in mix.values())
food_kg = food_kcal / mean_density / 1000
print(f"3-day food {food_kcal} kcal at weighted density {mean_density:.2f} kcal/g = {food_kg:.2f} kg")
chk("food density", mean_density, 4.5, 0.2)
tot = sum(m for _, m in bag) + food_kg
print(f"pack total {tot:.2f} kg")
for bw in (55, 70, 90):
    print(f"body {bw} kg: 10 % = {0.10*bw:.1f} kg, 15 % = {0.15*bw:.1f} kg -> {'OK' if tot <= 0.15*bw else 'OVER: drop or share items'} ({100*tot/bw:.1f} %)")
chk("pack total (items 9.95 kg + food 1.64 kg)", tot, 11.59, 0.02)
chk("pack exceeds 15 % of a 70 kg body", float(tot > 0.15 * 70), 1.0, 0)
print("lightest body weight for which this pack is within 15 %:", round(tot / 0.15, 1), "kg")

# ---------------------------------------------------------------- T10 wildfire
print("\n== T10 wildfire: arrival time and safety-zone size ==")
def arrival_h(d_km, v_fire): return d_km / v_fire
def margin(d_fire, v_fire, d_safe, v_me): return arrival_h(d_fire, v_fire) / (d_safe / v_me)
for dfire, vf, dsafe, vme in ((4, 3, 3, 4), (4, 6, 3, 4), (2, 3, 3, 2.5), (8, 5, 3, 4)):
    m = margin(dfire, vf, dsafe, vme)
    print(f"fire {dfire} km away at {vf} km/h, safe ground {dsafe} km at {vme} km/h: arrives {arrival_h(dfire,vf):.2f} h, you need {dsafe/vme:.2f} h, margin ratio {m:.2f} -> {'GO NOW (ratio >= 2)' if m>=2 else 'TOO TIGHT: shelter in the best bare ground or water you can reach first'}")
chk("margin example 1", margin(4, 3, 3, 4), 1.778, 0.001)
print("safety zone: separation >= 4 x flame height (Butler and Cohen 1998); circular zone radius r = 4h + 2 m for people and gear")
for hflame in (1, 3, 10, 30):
    sep = 4 * hflame
    print(f"flame height {hflame:3d} m -> separation {sep:4d} m; bare circle diameter {2*(sep)+4:4d} m")
chk("separation for 10 m flames", 4 * 10, 40, 0)

# ---------------------------------------------------------------- T11 vehicle
print("\n== T11 stranded vehicle: fuel at 10 minutes idle per hour (UNVERIFIED idle flow 0.8-1.5 L/h) ==")
for flow in (0.8, 1.2, 1.5):
    per_h = flow * 10 / 60
    print(f"idle {flow} L/h: {per_h:.2f} L per hour -> {24*per_h:.1f} L per 24 h; 40 L tank with 1/4 kept in reserve lasts {30/per_h:.0f} h")
chk("idle 1.2 L/h x 10 min", 1.2 * 10 / 60, 0.2, 1e-9)

# ---------------------------------------------------------------- T12 breathing
print("\n== T12 STOP breathing: in 4 s, hold 4 s, out 6 s, five cycles ==")
cyc = 4 + 4 + 6
chk("seconds for 5 cycles", 5 * cyc, 70, 0)

print("\nFAILS:", fails)
sys.exit(1 if fails else 0)
